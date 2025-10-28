# AstroPlafond
For putting constellations above your bed and checking if they fit in your ceiling.  
Put the stars coordinates in the input file, run the script and presto, it's ~~Kirby~~ an output file with the updated coordinates so that all the stars fit on your ceiling !

# Requirements
- Python
- [NumPy](https://numpy.org/) module

# Input file structure
Each value in the input file must be set in a single line, no empty lines inbetween the values.  
Each star has two value that must be set in this order :
- Its azimuth angle in degree
- Its distance relative to the center of your stars' plan (the furthest star being 1 unit away from the center, all other stars being a fraction of that unit)  
The first set of value **MUST** be the one of the furthest away star. The order of the other sets should not matter for the script, but the calculating of the distances rely on the first one being one unit.  
All decimals must be expressed with a . and not a ,

## Input file Exemple
Let's take two stars A and B, A being at a 10° angle and the furthest away, and B being at a 197° angle and at half the distance from the center relative to A.  
The input file would look like this :
>10  
>1  
>197  
>0.5  

You should now be good to go.  
Good Luck !
