##### ​K1.2.1 Overview of the constraints on
AArch64 UNPREDICTABLE behaviors

##### K1.2.1 Overview of the constraints on AArch64 <span class="small">UNPREDICTABLE</span> behaviors

The term <span class="small">UNPREDICTABLE</span> describes a number of cases where the architecture has a feature that software must not use. For execution in AArch64 state, the Armv8-A and later architectures specify a narrow range of permitted behaviors. This range is the range of <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. All implementations that are compliant with the architecture must follow the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior.

> #### Note
>
> Software designed to be compatible with the Armv8-A and later architectures must not rely on these <span class="small">CONSTRAINED UNPREDICTABLE</span> cases being handled in any way other than those listed under the heading <span class="small">CONSTRAINED UNPREDICTABLE</span>.
