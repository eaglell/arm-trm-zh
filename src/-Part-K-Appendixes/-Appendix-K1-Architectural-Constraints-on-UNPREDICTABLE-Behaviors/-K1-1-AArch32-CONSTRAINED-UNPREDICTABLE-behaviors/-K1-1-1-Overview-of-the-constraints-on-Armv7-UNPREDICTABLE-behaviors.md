##### ​K1.1.1 Overview of the constraints on Armv7
UNPREDICTABLE behaviors

##### K1.1.1 Overview of the constraints on Armv7 <span class="small">UNPREDICTABLE</span> behaviors

The term <span class="small">UNPREDICTABLE</span> describes a number of cases where the architecture has a feature that software must not use. For execution in AArch32 state, where previous versions of the architecture define behavior as <span class="small">UNPREDICTABLE</span>, from the introduction of Armv8-A the architecture specifies a narrow range of permitted behaviors. This range is the range of <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. All implementations that are compliant with the architecture must follow the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior.

> #### Note
>
> Software designed to be compatible with the Armv8-A and later architectures must not rely on these <span class="small">CONSTRAINED UNPREDICTABLE</span> cases.
