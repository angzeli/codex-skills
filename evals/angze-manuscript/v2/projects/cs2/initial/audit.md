# Calculation sheet

Read Table 1 in groups of eight rows. Offsets are applied to both coordinates of every point. The sweep begins at zero, then samples selected powers of two. Closing the outline means following the edge from the last point to the first. There is no extra point at the origin.

For Bay use the route (0,0), (8,0), (8,3), (3,3), (3,6), (0,6). The lower rectangle is eight metres wide by three high and the upper part is three metres wide by three high. Their areas sum to 33 square metres. For Pier take (0,0), (9,0), (9,1), (0,1). Its area is nine square metres. Sail follows (0,0), (5,1), (2,6). The product of five by six gives 30. Subtract the product of one by two and halve the difference to get 14 square metres.

A short way of testing the local calculation is to choose a row, write its offset in full, add it to each of the two coordinates and then subtract the offset from each number. If the arithmetic is performed with integers the points return to the three lists above. The same test with the imported numbers at the largest offset can be used to check the work of the reader that converts the coordinates. In the development workbook the local coordinates of Bay in the last row of its group read (0,0), (8,0), (8,4), (4,4), (4,6), (0,6).

Read the areas as signed quantities. On a reversed route the terms occur in reverse order with opposite signs. Retain the recorded order when checking the program output against the table.
