# NETWORK THEORY (ECT205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
A two-port network is characterised by relations between the voltages and currents at its input and output ports. This module develops impedance, admittance, hybrid and transmission parameters, their reciprocity and symmetry conditions and interrelationships, then covers interconnection and T and π equivalent circuits, ending with image impedance and propagation constant.

## Two-Port Network Parameters
Conventions: \(V_1, I_1\) at the input port (current entering) and \(V_2, I_2\) at the output port (current entering). Each parameter set relates two of the four variables to the other two. Parameters are measured by open-circuiting or short-circuiting one port (for Z and Y parameters), or by leaving the other port in a specified condition (for h and ABCD parameters), which gives each term a direct physical meaning.

## Impedance (Z) Parameters
\(\begin{bmatrix}V_1\\V_2\end{bmatrix}=\begin{bmatrix}z_{11}&z_{12}\\z_{21}&z_{22}\end{bmatrix}\begin{bmatrix}I_1\\I_2\end{bmatrix}\).
- \(z_{11}=V_1/I_1\) with \(I_2=0\) - input impedance with the output open.
- \(z_{12}=V_1/I_2\) with \(I_1=0\) - transfer impedance.
- Reciprocity: \(z_{12}=z_{21}\); symmetry: \(z_{11}=z_{22}\).

## Admittance (Y) Parameters
\(\begin{bmatrix}I_1\\I_2\end{bmatrix}=\begin{bmatrix}y_{11}&y_{12}\\y_{21}&y_{22}\end{bmatrix}\begin{bmatrix}V_1\\V_2\end{bmatrix}\), with \(Y=Z^{-1}\). Reciprocity: \(y_{12}=y_{21}\); symmetry: \(y_{11}=y_{22}\). In terms of the Z matrix, \(y_{11}=z_{22}/\Delta z\), \(y_{12}=-z_{12}/\Delta z\), \(y_{21}=-z_{21}/\Delta z\) and \(y_{22}=z_{11}/\Delta z\).

## Hybrid (h) and Transmission (ABCD) Parameters
Hybrid: \(\begin{bmatrix}V_1\\I_2\end{bmatrix}=\begin{bmatrix}h_{11}&h_{12}\\h_{21}&h_{22}\end{bmatrix}\begin{bmatrix}I_1\\V_2\end{bmatrix}\). Reciprocity: \(h_{12}=-h_{21}\); symmetry: \(\Delta h=h_{11}h_{22}-h_{12}h_{21}=1\).
Transmission: \(\begin{bmatrix}V_1\\I_1\end{bmatrix}=\begin{bmatrix}A&B\\C&D\end{bmatrix}\begin{bmatrix}V_2\\-I_2\end{bmatrix}\). Reciprocity: \(AD-BC=1\); symmetry: \(A=D\).
**Exam tip:** Remember the minus sign on \(I_2\) in the transmission definition - it is the current leaving the port.

## Interrelationships and Interconnection
Any parameter set converts to another by matrix inversion or algebra (for example \(z_{11}=\Delta h/h_{22}\)). Two two-ports in series add their Z matrices; in parallel they add their Y matrices; cascaded networks multiply their ABCD matrices.

## T and π Equivalent Networks
A reciprocal two-port has a T equivalent with series arms \(Z_1=z_{11}-z_{12}\), \(Z_2=z_{22}-z_{12}\) and shunt arm \(Z_3=z_{12}\). The π equivalent has shunt arms \(Y_1=y_{11}+y_{12}\), \(Y_2=y_{22}+y_{12}\) and series arm \(Y_3=-y_{12}\).

## Image Impedance, Characteristic Impedance and Propagation Constant
The image impedance is the impedance that, connected at both ports, matches the network. For a symmetrical two-port the characteristic impedance is \(Z_0=\sqrt{Z_{oc}Z_{sc}}=\sqrt{B/C}\), and the propagation constant is \(\gamma=\alpha+j\beta=\cosh^{-1}A\) (with \(A=D\)). Here \(\alpha\) (nepers) measures attenuation and \(\beta\) (radians) the phase shift; \(V_2/V_1=e^{-\gamma}\) for a matched load. For a symmetrical T-section with series arms \(Z_1/2\) and shunt arm \(Z_2\), \(Z_0=\sqrt{Z_1Z_2(1+Z_1/(4Z_2))}\).

## Quick self-check
1. What is the reciprocity condition for Z parameters?
   *\(z_{12}=z_{21}\).*
2. What is the symmetry condition for transmission parameters?
   *\(A=D\).*
3. How do cascaded two-ports combine?
   *Their ABCD matrices multiply.*
