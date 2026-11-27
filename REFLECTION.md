# Reflection

Name: Anapat

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My first set of tests are simple tests per method and it caught 3 of 11 bugs. At the end after adding test for the cases in the hints, the tests caught all 11.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> I only checked the result of divide and not the number it was called on so I missed that divide could change x itself. I added test_arithmetic_does_not_change_operands which checks that x and y stay the same after x.divide(y) and the other operations.
