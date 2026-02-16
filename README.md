# Chapter 4 Exercises

## Exercise 4.11.1
I'm surprised by Trevor's use of for loops and draw_polyline to draw the rectangle and find it quite clever. I am curious how it performs against simply giving the direct forward and left commands to the turtle. I could see myself using Trevor's solution if my program contained many shape drawing functions.

## Exercise 4.11.2
My thoughts are same on Trevor's solution here as they were on Exercise 4.11.1.

## Exercise 4.11.3
Trevor's solution was anticipated after viewing his solution to exercises 4.11.1 and 4.11.2. I see the benefit of his approach over mine, as it is more generalized than mine.

## Exercise 4.11.4
Trevor's solution is a lot simpler than mine, and also uses the draw_polyline function to handle moving and rotating the turtle. I would use his over mine.

## Exercise 4.11.5
Trevor's solution is way simpler than mine. I was bogged down with the math on this one and didn't have a clear idea what my program is expected to make. 

One thing I noticed in his solution after checking it out is that defining the flower by the radius of the circle that the arcs follow results in very small flowers. This is something I attempted to address in my solution, where I defined the size of the petals and flowers by the length of the petals from base to tip.
Instead of taking radius for functions flower and petal, I made them take this petal length and derived the radius from it for the arc function to work.