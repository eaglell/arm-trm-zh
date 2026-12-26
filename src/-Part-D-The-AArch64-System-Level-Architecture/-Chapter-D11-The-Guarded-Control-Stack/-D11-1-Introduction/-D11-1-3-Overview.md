##### ​D11.1.3 Overview

##### D11.1.3 Overview

<div class="documents-inline-definition-list">

I <sub>VCTSV</sub>  
<div id="vctsv">

The Guarded Control Stack protects against use of procedure return instructions to return anywhere other than the return address created when the procedure was called.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CQCMQ</sub>  
<div id="cqcmq">

Optionally, the Guarded Control Stack protection of procedure return instructions does not require the instruction sequences for function calls, prologues, or epilogues to be modified.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DMTVT</sub>  
<div id="dmtvt">

The Guarded Control Stack provides protection against using exception return instructions to return anywhere other than the intended return address, for exceptions taken within the same Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPDGB</sub>  
<div id="hpdgb">

The Guarded Control Stack provides the ability to capture the call stack for multiple concurrent applications.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YYFJV</sub>  
<div id="yyfjv">

The contents of the Guarded Control Stack are immutable to software running at the same Exception level, unless explicitly permitted by a higher Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGPWS</sub>  
<div id="tgpws">

The contents of the Guarded Control Stack are readable to software running at the same Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JGNWV</sub>  
<div id="jgnwv">

The management of the Guarded Control Stack does not require a call to privileged code when using various performance critical user space software constructs which manipulate the main stack or switch between multiple stacks. Such software constructs include soft exceptions, setjmp/longjmp, and software threads.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DLBKT</sub>  
<div id="dlbkt">

The Guarded Control Stack supports protection and recording in AArch64 state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JXYXZ</sub>  
<div id="jxyxz">

The Guarded Control Stack is not supported in AArch32 state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LFRDH</sub>  
<div id="lfrdh">

The Guarded Control Stack supports capturing the call stack for kernel and user space software independently.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KLBVV</sub>  
<div id="klbvv">

When switching between stacks within an Exception level, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> provides the ability to switch between different Guarded Control Stacks without affecting the immutability of any of the Guarded Control Stacks.

</div>

</div>
