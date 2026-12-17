Implementa la función `is_leap_year()`, que recibe un año en forma de número y determina si es bisiesto o no. Un año será bisiesto si es múltiplo de (es decir, se divide sin resto entre) 400, o si a la vez es múltiplo de 4 y no es múltiplo de 100. Como ves, en la definición ya está contenida toda la lógica necesaria; solo queda trasladarla al código:

```python
is_leap_year(2018)  # false
is_leap_year(2017)  # false
is_leap_year(2016)  # true
```

Hay varias condiciones porque la Tierra da la vuelta al Sol en unos 365 días, 5 horas y 49 minutos. En cuatro años las horas sobrantes suman casi un día completo, por eso a cada cuarto año se le añade un día. Faltan unos 45 minutos para completar el día, y en 400 años se acumulan tres días de más. Los eliminan los años divisibles por 100 que no son divisibles por 400. Por eso 1900 fue un año común y 2000 fue bisiesto.

La multiplicidad se puede comprobar así:

```python
# % - devuelve el resto de la división del operando izquierdo entre el derecho
# Comprobamos que number es múltiplo de 10
number % 10 == 0

# Comprobamos que number no es múltiplo de 10
number % 10 != 0
```
