In Python, just as in other programming languages, loops are statements used to repeatedly execute a block of code. Using loops avoids duplicating code and allows you to specify the number of iterations and the conditions for the loop. Python supports both `for` loops and `while` loops.

## for
The `for` statement is used to iterate over iterable objects, such as lists and strings. (Python Software Foundation [PSF], n.d.)

```python
some_list = [1, 3, 5, 7, 9]

for a in some_list:
  print(a)
```

This code will output 1, 3, 5, 7, and 9 in sequence. The `for` loop assigns the corresponding values from the list to `a` one by one.

If we want to specify the number of times a loop runs instead of iterating over an iterable object, we can use the `range` function.

```python
for a in range(0, 10, 2):
  print(a)
```
  
This code will output 0, 2, 4, 6, and 8 in sequence. The three parameters of the `range` function are start, end, and step. This for loop assigns values to a starting from 0, incrementing by 2 in each iteration up to, but not including 10 (Python Software Foundation [PSF], n.d.). This is equivalent to `for(int i = 0; i < 10; i += 2)` in languages such as Java, C# and C++.

## while
`while` is a statement used to perform a loop based on a `true` condition (Python Software Foundation [PSF], n.d.). 

```python
a = 0

while a < 10:
    print(a)
    a += 2
```

This code will output 0, 2, 4, 6, and 8 in sequence. The while loop checks the condition `a < 10` before each iteration. As long as it remains `true`, the code inside the while statement executes repeatedly.

## Exiting a loop and jump over remaining code
In both types of loops, we can use `break` statement to terminate the loop early (Python Software Foundation [PSF], n.d.).

```python
# for
for a in range(0, 10, 2):
  if a >= 8:
      break
  print(a)

# while
b = 0

while b < 10:
    if b >= 8:
        break
    print(b)
    b += 2
```

These two loops will now only output 0, 2, 4, and 6 in sequence, because we used `break` statement to terminate the loop early.

In both types of loops, we can use `continue` statement to proceed to the next iteration early (Python Software Foundation [PSF], n.d.).

```python
# for
for a in range(0, 10, 2):
  if a == 4:
      continue
  print(a)

# while
b = 0

while b < 10:
    if b == 4:
        b += 2
        continue
    print(b)
    b += 2
```

These two loops will now only output 0, 2, 6, and 8 in sequence, because we used `continue` statement to skip the subsequent output code when the variable is 4.

## Else in loops
Both types of loops can use an `else` clause. This is used to execute a block of code after the loop completes normally without being terminated by a `break` statement (Python Software Foundation [PSF], n.d.).

```python
# for
for a in range(0, 10, 2):
  print(a)
else:
    print("Loop finished normally without break")

# while
b = 0

while b < 10:
    print(b)
    b += 2
else:
    print("Loop finished normally without break")
```

These two loops will now output 0, 2, 4, 6, 8 and "Loop finished normally without break" in sequence.

# references : 
Python Software Foundation. (n.d.). Built-in types: Ranges. Python 3.14 documentation. 
https://docs.python.org/3.14/builtins/stdtypes.html#range

Python Software Foundation. (n.d.). Compound statements: The for statement. Python 3.14 documentation. 
https://docs.python.org/3.14/reference/compound_stmts.html#index-6

Python Software Foundation. (n.d.). Compound statements: The while statement. Python 3.14 documentation. 
https://docs.python.org/3.14/reference/compound_stmts.html#index-4

Python Software Foundation. (n.d.). Simple statements: The break statement. Python 3.14 documentation. 
https://docs.python.org/3.14/reference/simple_stmts.html#index-30

Python Software Foundation. (n.d.). Simple statements: The continue statement. Python 3.14 documentation. 
https://docs.python.org/3.14/reference/simple_stmts.html#index-33