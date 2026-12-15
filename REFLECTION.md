# Statistics Calculator Reflection

## 1․ Using the Adjust Tool

If the user enters adjust 3 offset=2 scale=4‚ the calculator
first splits the command from the number and any other options․

The CLI considers all input to be text․ Here‚ it considers "adjust" a distinct value․
operation‚ "3" as value and "offset=2" and "scale=4" as options․

The CalculationFactory checks if the operation exists and if the
options are accepted․ The factory code converts numeric options to
Floats‚ and a Calculation object translates the input value into an
a float․

The factory method creates a Calculation object but doesn't perform the calculation․
math yet․

When CalculateCommand․execute() is called‚ it sends the calculation․
to the calculator session․ The calculator session calls get_result()․
runs the adjust operation․

The calculator computes (3 + 2) * 4 = 20․

The session saves the calculation and the result of the calculation‚ which is 20․0․
into history․ The calculator displays "Result: 20․0000"․

## 2․ Problems with Computing Announcements

If the user types span 1‚ the factory creates the calculation․
object because span is a function that accepts multiple arguments․

When the calculation is executed‚ the span function sets the rendering of the section․
Many values were entered․ There is only one value‚ so it is not․
raises a ValueError․

An error message is propagated to the caller by get_result() in the calculator object․
session and command until the CLI catches it and displays the message
the error message․

The computation was aborted prior to reaching the line that read
saves the result‚ the history remains unchanged․

If the user enters last‚ the calculator retrieves the most․
recent successful calculation․ A prior calculation
was the adjust example‚ it lists:

adjust 3․0 offset=2․0 scale=4․0 = 20․0000

It does not try to update the answer․

## 3․ Static and Instance Methods

Static methods are suitable for mathematical functions․
they can calculate the numbers using the provided information․
needing to construct an object or remember previous computations․

For example‚ Operations․adjust() and Operations․span() are․
static methods․

Instance methods are useful for giving a command new⎟
information about the object in the object․

For example‚ LastCommand uses self․session to access the
current calculator's history․

## 4․ Understanding *args and **kwargs

*args is used to pass several arguments to a function․
These arguments are collected in a tuple․

For example‚ a span command can accept arguments of two‚ three‚ or other numbers․
having to define a function for every possible number of inputs․

**kwargs passes keyword arguments to a function․ These are
arguments are stored in a dictionary․

For example‚ offset and scale are named arguments used by the function․
adjust operation․

In my calculator‚ these are represented as *values․
and **options․

## 5․ Factory Pattern and Command Pattern

The Factory Pattern can be used to select the appropriate object․
operation and building a calculation object․

The Command Pattern is responsible for organizing different behaviors․
actions the calculator can perform․

For example‚ the factory performs a calculation for addition․
while CalculateCommand executes it in the session․
LastCommand returns the last stored calculation․

Separating these roles increases the utility of the calculator․
to understand‚ use‚ and further develop․

## 6․ EAFP and LBYL

LBYL means Look Before You Leap․ This approach includes checking to see if an action will succeed․
a prerequisite for an action․

I used this approach in the span function to test this case․
user input at least two numbers and calculated their difference
between the maximum and minimum values․

This is important as Python can find the
maximum and minimum of a single number‚ the assignment requires
at least two readings․

EAFP stands for Easier to Ask Forgiveness than Permission․
This refers to attempting to carry out an action and handling errors․
if something goes wrong․

Example: A factory seeks to improve a manufacturing process․
dictionary and handling KeyError if the operation doesn't work
not exist․

## 7․ Explanation of My Tests

Test Adjust Order

I attempted to determine whether the calculator adds the offset before․
multiplying by the scale․ The correct answer is 16․
If multiplication were done first on the calculator‚ the answer would be 13․

Test Adjust Default Scale

I tested a negative offset with no scale value․
This tells the calculator to use the default scale of 1․
and returns 8․

Test Span Negative Numbers

I used negative numbers and repeats to test․
the calculator computes the maximum and minimum values correctly
numbers without assuming the largest number is positive․

Test Span Empty

I tried a case with no numeric input․
The calculator program should throw a ValueError instead of returning․
an incorrect result․

Test Invalid Adjust Option

I added discount as an unsupported choice to cover that․
the factory rejects parameters that are not allowed․

Test Failed Calculation Preserves History

I performed a correct addition and an incorrect one․
span calculation․ I confirmed that the failed calculation was not in the
not saved and that the last command still displayed the
previous successful result․

This test will catch the history bug in the original release of the software․
calculator stored the placeholder before performing the calculation․

## 8․ What I Learned

One of the most valuable things I've learned from this practice
test tested the interactions between other Python files and classes․

I also gained knowledge about the order of operations when saving․
calculations and automated tests to detect bugs․
problems in a program․

Understanding factory and command design patterns
splitting tasks was valuable in learning about a bigger organization․
application can be organized․

