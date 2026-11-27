n1 <- 0
op <- 0
n2 <- 0
finres <- 0

DISPLAY("Enter First Value")
n1 <- INPUT()

REPEAT UNTIL((op > 0) AND (op < 5))
{
  DISPLAY("Enter Form Of Operation")
  DISPLAY("1. Addition")
  DISPLAY("2. Subtraction")
  DISPLAY("3. Multiplication")
  DISPLAY("4. Division")
  op <- INPUT()
}

DISPLAY("Enter Second Value")
n2 <- INPUT()

IF(op = 1)
{
  finres <- n1 + n2
}
ELSE
{
  IF(op = 2)
  {
    finres <- n1 - n2
  }
  ELSE
  {
    IF(op = 3)
    {
      finres <- n1 * n2
    }
    ELSE
    {
      REPEAT UNTIL(NOT(n2 = 0))
      {
        DISPLAY("Cannot divide by 0. Enter a non-zero Second Value:")
        n2 <- INPUT()
      }
      finres <- n1 / n2
    }
  }
}

DISPLAY("Final Result:")
DISPLAY(finres)
    {
      finres = n1 / n2
    }
  }
}

DISPLAY("Final Result:")
DISPLAY(finres)
