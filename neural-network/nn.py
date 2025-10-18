# pylint: disable=missing-function-docstring, missing-class-docstring, missing-module-docstring

import os

from itertools import chain
from abc import abstractmethod, ABC
from typing import Optional, Literal

import numpy as np

from numpy.typing import NDArray, DTypeLike

type FloatType = np.float32 | np.float64
type BoolType = np.bool_

# fmt:off
xp = np
if os.environ.get("GPU") == "1":
    try:
        import cupy as cp
        xp = cp
    except ImportError:
        print("Cupy is not available!")
# fmt:on


class Layer(ABC):
    """
    Interface for any differentiable parametrized NDArray function with
    parameters `θ` that takes a single NDArray `x` and returns a single NDArray `y
    = Layer(x; θ)`.
    """

    x: Optional[NDArray[FloatType]]  # Reference to the inputs of the layer
    y: Optional[NDArray[FloatType]]  # Reference to the outputs of the layer

    @abstractmethod
    def reset(self) -> None:
        """Initialize the layer."""
        raise NotImplementedError

    @abstractmethod
    def parameters(self) -> list[NDArray[FloatType]]:
        """Return a list of references to the parameters of the layer."""
        raise NotImplementedError

    @abstractmethod
    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        """
        Return a list of references to the gradients ∂Loss/∂θ of the loss
        function w.r.t. the parameters, in the same order as the `.parameters()`
        method.
        """
        raise NotImplementedError

    @abstractmethod
    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        """
        Propagate the input `x` forward through the layer and return the output.
        Save the references to the input and output respectively in `self.x` and
        `self.y`.
        """
        raise NotImplementedError

    @abstractmethod
    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        """
        Given ∂Loss/∂y (`grad_y`):
            * compute ∂Loss/∂x and ∂Loss/∂θ (where θ are the layer's params);
            * return ∂Loss/∂x;

        NOTE: We assume that the layers are connected in a simple path (i.e. the
        computation graph is linear) and thus we don't have to keep and
        accumulate the gradients ∂Loss/∂y in the layer itself, but can instead
        just dynamically pass ∂Loss/∂y while traversing this linear computation
        graph.
        """
        raise NotImplementedError


class Sequential(Layer):
    def __init__(self, *layers: Layer):
        self.layers: tuple[Layer, ...] = layers
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None
        self.reset()

    def reset(self):
        self.x = None
        self.y = None
        for layer in self.layers:
            layer.reset()

    def parameters(self) -> list[NDArray[FloatType]]:
        return list(chain(*(layer.parameters() for layer in self.layers)))

    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        return list(chain(*(layer.gradients() for layer in self.layers)))

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        for layer in self.layers:
            x = layer.forward(x, training)
        self.y = x
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        for layer in reversed(self.layers):
            grad_y = layer.backward(grad_y)
        return grad_y


class Residual(Layer):
    def __init__(self, layer: Layer):
        self.layer: Layer = layer
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None
        self.reset()

    def reset(self) -> None:
        self.x = None
        self.y = None
        self.layer.reset()

    def parameters(self) -> list[NDArray[FloatType]]:
        return self.layer.parameters()

    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        return self.layer.gradients()

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = self.layer.forward(x, training) + x
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        return self.layer.backward(grad_y) + grad_y


class Activation(Layer):
    def reset(self):
        self.x = None
        self.y = None

    def parameters(self) -> list[NDArray[FloatType]]:
        return []

    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        return []


class Sigmoid(Activation):
    def __init__(self):
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = 1.0 / (1.0 + xp.exp(-x))
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.y is not None
        return grad_y * (self.y * (1.0 - self.y))


class Tanh(Activation):
    def __init__(self):
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = xp.tanh(x)
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.y is not None
        return grad_y * (1 - self.y**2)


class ReLU(Activation):
    def __init__(self):
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = xp.maximum(0, x)
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.y is not None
        return grad_y * (self.y > 0)


class GELU(Activation):
    def __init__(self):
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = 0.5 * x * (1 + xp.tanh(0.8 * x))
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.y is not None
        assert self.x is not None
        a = 0.8
        return grad_y * ((1.0 + xp.tanh(a * self.x)) * (0.5 + a * (self.x - self.y)))


class Dropout(Layer):
    def __init__(self, p: float):
        assert 0 < p <= 1
        self.x: Optional[NDArray[FloatType]] = None
        self.y: Optional[NDArray[FloatType]] = None
        self.p: float = p
        self.mask: Optional[NDArray[BoolType]] = None

    def reset(self):
        self.x = None
        self.y = None
        self.mask = None

    def parameters(self) -> list[NDArray[FloatType]]:
        return []

    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        return []

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        if training:
            # Save the dropout mask for backward pass
            self.mask = xp.random.rand(*x.shape) > self.p
            self.y = x * self.mask
        else:
            self.y = x * (1 - self.p)
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.mask is not None
        return grad_y * self.mask


class Linear(Layer):
    def __init__(
        self,
        vsize: int,
        hsize: int,
        init_method: Literal["Xavier", "He"] = "He",
        dtype: DTypeLike = xp.float32,
    ):
        self.vsize: int = vsize
        self.hsize: int = hsize
        self.init_method: Literal["Xavier", "He"] = init_method
        self.dtype: DTypeLike = dtype

        # Input and output NDArrays
        self.x: Optional[NDArray[FloatType]]
        self.y: Optional[NDArray[FloatType]]

        # Parameters and gradients
        self.w: NDArray[FloatType]
        self.b: NDArray[FloatType]
        self.grad_w: Optional[NDArray[FloatType]]
        self.grad_b: Optional[NDArray[FloatType]]

        self.reset()

    def reset(self):
        # Input and output reset
        self.x = None
        self.y = None

        # Weights initialization
        match self.init_method:
            case "Xavier":
                scale = xp.sqrt(6 / (self.vsize + self.hsize))
                self.w = xp.random.uniform(-scale, +scale, size=(self.vsize, self.hsize)).astype(self.dtype)
            case "He":
                scale = xp.sqrt(4 / (self.vsize + self.hsize))
                self.w = xp.random.normal(0, scale, size=(self.vsize, self.hsize)).astype(self.dtype)
            case _:
                raise ValueError(f"Unrecognised {self.init_method=}")

        # Bias initialization
        self.b = xp.zeros(shape=(self.hsize,), dtype=self.dtype)

        # Gradients initialization
        self.grad_w = None
        self.grad_b = None

    def parameters(self) -> list[NDArray[FloatType]]:
        return [self.w, self.b]

    def gradients(self) -> list[Optional[NDArray[FloatType]]]:
        return [self.grad_w, self.grad_b]

    def forward(self, x: NDArray[FloatType], training: bool) -> NDArray[FloatType]:
        self.x = x
        self.y = self.b + x @ self.w
        return self.y

    def backward(self, grad_y: NDArray[FloatType]) -> NDArray[FloatType]:
        assert self.x is not None
        self.grad_w = self.x.T @ grad_y
        self.grad_b = grad_y.sum(axis=0)
        grad_x = grad_y @ self.w.T
        return grad_x


class Embedding(Layer): ...


class LayerNorm(Layer): ...


class MultiHeadSelfAttention(Layer): ...


# ==================================================================================================
# ==================================================================================================


def softmax(x: NDArray[FloatType]) -> NDArray[FloatType]:
    m = x.max(axis=1, keepdims=True)
    y: NDArray[FloatType] = xp.exp(x - m)
    return y / y.sum(axis=1, keepdims=True)


def sigmoid(x: NDArray[FloatType]) -> NDArray[FloatType]:
    return 1 / (1 + xp.exp(-x))


# ==================================================================================================
# ==================================================================================================


class Optimizer(ABC):
    # References to the parameters of the model
    parameters: list[NDArray[FloatType]]

    @abstractmethod
    def __init__(self, parameters: list[NDArray[FloatType]], *args, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def apply(self, gradients: list[NDArray[FloatType]]) -> None:
        """
        Given the list of gradfients ∂Loss/∂θ of the loss function w.r.t. the
        parameters in the same order as in the `self.parameters` list, apply the
        gradients and advance the optimizer.
        """
        raise NotImplementedError


class Adam(Optimizer):
    def __init__(
        self,
        parameters: list[NDArray[FloatType]],
        lr: float,
        betas: tuple[float, float] = (0.9, 0.999),
        eps: float = 1e-8,
        l2_penalty: Optional[float] = None,
    ):
        self.lr: float = lr
        self.beta1: float = betas[0]
        self.beta2: float = betas[1]
        self.eps: float = eps
        self.l2_penalty: Optional[float] = l2_penalty
        self.t: int = 0

        self.parameters: list[NDArray[FloatType]] = parameters
        self.means: list[NDArray[FloatType]] = [xp.zeros(param.shape, param.dtype) for param in self.parameters]
        self.variances: list[NDArray[FloatType]] = [xp.zeros(param.shape, param.dtype) for param in self.parameters]

    def apply(self, gradients: list[NDArray[FloatType]]):
        # Update time step
        self.t += 1

        for p, m_p, v_p, grad_p in zip(self.parameters, self.means, self.variances, gradients):
            # Apply L2 regularization
            if self.l2_penalty:
                grad_p += self.l2_penalty * p

            # Update means
            m_p *= self.beta1
            m_p += (1 - self.beta1) * grad_p

            # Update variances
            v_p *= self.beta2
            v_p += (1 - self.beta2) * grad_p**2

            # Compute unbiased estimators
            mhat_p = m_p / (1 - self.beta1**self.t)
            vhat_p = v_p / (1 - self.beta2**self.t)

            # Update parameters
            p -= self.lr * mhat_p / (self.eps + xp.sqrt(vhat_p))


# ==================================================================================================
# ==================================================================================================

if __name__ == "__main__":
    from math import ceil
    from tqdm import trange
    from mnists import MNIST

    print(xp.__name__)

    def onehot(y: NDArray, dtype: DTypeLike = np.float32) -> NDArray:
        one_hot = np.zeros((y.shape[0], np.max(y) + 1))
        one_hot[np.arange(y.shape[0]), y] = 1
        return one_hot.astype(dtype)

    def chunks(arr: NDArray, size: int):
        for i in range(0, len(arr), size):
            yield arr[i : i + size]

    mnist = MNIST()

    X_train = mnist.train_images().astype(np.float32) / 255.0
    X_train = X_train.reshape(-1, 28 * 28)
    y_train = mnist.train_labels()
    y_train = onehot(y_train)

    size = 60_000
    X_train = X_train[:size, ...]
    y_train = y_train[:size, ...]

    permutation = np.random.permutation(len(X_train))
    X_train = X_train[permutation, ...]
    y_train = y_train[permutation, ...]

    X_test = mnist.test_images().astype(np.float32) / 255.0
    X_test = X_test.reshape(-1, 28 * 28)
    y_test = mnist.test_labels()

    model = Sequential(
        Dropout(p=0.2),
        Linear(vsize=784, hsize=512),
        GELU(),
        Dropout(p=0.2),
        Linear(vsize=512, hsize=512),
        GELU(),
        Dropout(p=0.2),
        Linear(vsize=512, hsize=10),
    )

    batch_size = 512
    num_epochs = 50

    model.reset()

    optimizer = Adam(model.parameters(), lr=0.001)

    for epoch in (pbar := trange(num_epochs)):
        dataloader = zip(chunks(X_train, batch_size), chunks(y_train, batch_size))
        total = ceil(len(X_train) / batch_size)

        # Training phase
        for X_batch, y_batch in dataloader:
            # Forward pass
            X_batch, y_batch = xp.array(X_batch), xp.array(y_batch)
            logits = model.forward(X_batch, training=True)

            # Compute gradient of the loss function w.r.t. the outputs of the network, assuming that the
            # loss function is the cross entropy
            grad_y = 1 / len(X_batch) * (softmax(logits) - y_batch)

            # Backward pass (compute gradients)
            model.backward(grad_y)

            # Update parameters
            optimizer.apply(model.gradients())

        # Validation phase
        logits = model.forward(xp.array(X_test), training=False)
        if xp is not np:
            logits = logits.get()
        accuracy = 1 / len(y_test) * np.sum(np.argmax(logits, axis=1) == y_test)

        # Log progress
        pbar.set_description(f"Epoch {epoch+1:>3d} | Accuracy {accuracy:>2.2%} |")
