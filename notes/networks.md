# Sieci komputerowe

## Model OSI/ISO

```
 ==================================================
|        OSI/ISO        |         TCP/IP            |
|===================================================|
| Warstwa Aplikacji     |                           |
| Warstwa Prezentacji   |  Warstwa aplikacji        |
| Warstwa Sesji         |                           |
|---------------------------------------------------|
| Warstwa Transportowa  |  Warstwa transportowa     |
|---------------------------------------------------|
| Warstwa Sieciowa      |  Warstwa sieci            |
|---------------------------------------------------|
| Warstwa Łącza danych  |  Warstwa dostępu do siecu |
| Warstwa Fizyczna      |                           |
 ---------------------------------------------------
```

w. fizyczna - odpowiada za kodowanie strumienia danych do postaci sygnałów odpowiednich dla danego
medium transimisyjnego (kabel, eter) i przekazywaniem ich za pomocą tego medium

w. łącza danych - zajmuje się dostępem do mediuml; strukturalizauje informacje w formie **ramek**.
Zapewnia komunikację między **hostami** w ramach jednej sieci, dostarcza fizycznej adresacji hostów
(**MAC (Medium Access Control)**)

w. sieciowa - łączy sieci lokalne (na poziomie w. łącza danych) w większe systemy. Zajmuje się
przekazywaniem informacji między różnymi sieciami. Dostarcza **adresacji logicznej**.

w. transportowa - odpowiada za **segmentację** danych z warstw wyższych i ponowne ich złożenie w
punkcie docelowym. Zapewnia **Quality of Service (QoS)**

w. sesji - tworzy, zarządza i kończy sesje między komunikującymi się hostami.


w. prezentacji - dokonuje konwersji pomiędzy różnymi standardami kodowania

w. aplikacji - dostarcza aplikacji użytkownikowi

### Podstawowe pojęcia

**Protokół** - zestaw reguł wymiany informacji w obrębie **danej warstwy** modelu OSI/ISO
```           
              Protocol
      ...       <->         ...  
 -------------         -------------
| w. łącza d. | <->   | w. łącza d. |
 -------------         -------------
| w. fizyczna | <->   | w. fizyczna |
 -------------          -------------      
     Host1                  Host2

```

Porcja danych na poziomie warstwy n nosi nazwę **n-PDU** (**Protocol Data Unit**) i składa się
zawsze z:

- nagłówka (header)
- zawartości (payload)
- trailer

PDU z warstwy n+1 jest **enkapsulowane** w payload PDU z warstwy n. 

TODO:...


# Systemy rozproszone

## Twierdzenie CAP

- C (consistency) - all nodes should see the same data at the same time
- A (availability) - node failures do not prevent system from operating
- P (partition-tolerant) - the system continues to operate despite arbitrary message loss

Żaden system rozproszony nie może mieć jednocześnie wszystkich 3 własności C, A, P. Musimy zadowolić się jedynie dwiema wybranymi.

## REST (Representational State Transfer)

REST is a software architecture style that defines a pattern for client and server communications over a network. REST provides a set of constraints for software architecture to promote performance, scalability, simplicity, and reliability in the system.
