/*
 You’re a consultant for a major pizza chain that will be running a promotion where all 3-topping
 pizzas will be sold for a fixed price, and are trying to understand the costs involved.
 
 Given a list of pizza toppings, consider all the possible 3-topping pizzas, and print out the total
 cost of those 3 toppings. Sort the results with the highest total cost on the top followed by pizza
 toppings in ascending order.
 
 Break ties by listing the ingredients in alphabetical order, starting from the first ingredient,
 followed by the second and third.
 */
SELECT
    CONCAT(
        t1.topping_name,
        ',',
        t2.topping_name,
        ',',
        t3.topping_name
    ) AS pizza,
    t1.ingredient_cost + t2.ingredient_cost + t3.ingredient_cost AS total_cost
FROM
    pizza_toppings AS t1,
    pizza_toppings AS t2,
    pizza_toppings AS t3
WHERE
    t1.topping_name < t2.topping_name
    AND t2.topping_name < t3.topping_name
ORDER BY
    2 DESC,
    1