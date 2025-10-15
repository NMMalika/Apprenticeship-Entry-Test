 Explain how you would optimize a page that loads too slowly. Mention at least three causes and how you’d fix each.
   1.Large Image -Use lazy loading so that large images only loads,when they appear on the screen.
   2.Too many or Large Script-Move script to the bottom or to another file.
   3.Uncached content -Make use of caching,serving files closer to the user.

Quiz 5
   You’ve been given this code snippet:
           numbers = [1, 2, 3, 4, 5]
             for i in range(len(numbers)):
                if i % 2 == 0:
             numbers.remove(i)
          print(numbers)
   1. What’s wrong with the code?
            numbers.remove(i)
ValueError: list.remove(x): x not in list
      i is an index, not the actual list element.

    2. What will it output?
           ValueError: list.remove(x): x not in list
    3.How would you fix it to remove even numbers correctly?

Quiz 6
 Explain how you would use Git to collaborate on a team project with other developers.
 Mention at least:
One common Git command you use often.
      git push 

One problem you’ve faced while using Git and how you solved it.
   running git pull — because we had edited the same file in different branches.

   I manually resolved the differences, tested the code, then committed the resolved version:
