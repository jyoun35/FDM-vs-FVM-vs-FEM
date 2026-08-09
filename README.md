# FDM vs FVM vs FEM
Run script by running the 'main.py' file

Code prompts the user to draw a solution, then shows how that solution would be 
represented using FDM, FVM, and FEM.

Warnings:
- This code is only a visualization of how each method represents a solution; it
  does not actually solve a PDE.
- The drawn function must be continuous and must be a valid function, i.e., each
  x-value can have only one y-value.
- The FEM implementation uses a 2-point Gauss-Legendre quadrature to compute the
  integrals for the mass matrix and load vector. Therefore, the load vector is
  only strictly exact if the drawn curve behaves as a polynomial of degree 2 or
  less within each FEM element
  
TLDR; the code is not bulletproof, but it is intended as a useful reference for 
learning!