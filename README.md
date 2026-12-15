# Effective resistance in metric spaces: experiments

Code for the paper [Effective resistance in metric spaces](https://arxiv.org/abs/2306.15649) by Robi Bhattacharjee,
Alexander Cloninger, Yoav Freund and Andreas Oslandsbotn.

## Interactive demo

**[Try the demo in your browser](https://andreas.oslandsbotn.com/projects/effective-resistance/)**

**Close in space, far along the object.** The jaws of a scanned clamp close.

[![Animation: the jaws of a clamp close. The straight line between the jaw tips shrinks steadily, while the shortest path and the region-based effective resistance hardly change until the jaws meet. Then the path drops at once, and the resistance more gradually.](demo/pictures/closing-clamp.gif)](https://andreas.oslandsbotn.com/projects/effective-resistance/)

**A distance that settles.** Along the half moon, C is twice as far from A as B is.

[![Four charts of the effective resistance from A to B and from A to C on a half moon, for points and regions, with the counting and the Voronoi-mass measure.](demo/pictures/half-moon.png)](https://andreas.oslandsbotn.com/projects/effective-resistance/)

To run it yourself, open `demo/index.html`. It needs no installation. `demo/test.html` compares its numbers with Python (`demo/tools/make_expected.py`, `demo/tools/make_closing.py`).

## Licence

The code is under the [MIT licence](LICENSE). The scanned clamp (`demo/clamp.js`, `demo/clamp-closing.js` and
`demo/pictures/closing-clamp.gif`) is not: it is made from object 051 of the
[YCB Object and Model Set](https://www.ycbbenchmarks.com/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
