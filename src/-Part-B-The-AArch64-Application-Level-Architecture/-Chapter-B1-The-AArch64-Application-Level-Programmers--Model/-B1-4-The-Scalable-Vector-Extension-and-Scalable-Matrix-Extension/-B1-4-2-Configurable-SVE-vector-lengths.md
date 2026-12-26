##### ​B1.4.2 Configurable SVE vector
lengths

##### B1.4.2 Configurable SVE vector lengths

<div class="documents-inline-definition-list">

R <sub>KFTHG</sub>  
<div id="kfthg">

There are the following configurable vector lengths for the SVE scalable vector registers, Z0-Z31:

- *Effective Streaming SVE vector length* (SVL).

- *Effective Non-streaming SVE vector length* (NSVL).

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QQRNR</sub>  
<div id="qqrnr">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN requests an SVL. The architecturally defined SVL set is all powers of two from 128 to 2048 bits inclusive. Implementing any subset is permitted, up to and including the *Maximum implemented Streaming SVE vector length*. The subset is not required to be contiguous and is not required to start at 128 bits. Implementing a single SVL is permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWYBP</sub>  
<div id="nwybp">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN requests an NSVL. The architecturally defined NSVL set is all powers of two from 128 to 2048 bits inclusive. An implementation is required to implement all architecturally defined values up to and including the *Maximum implemented Non-streaming SVE vector length*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WDKGR</sub>  
<div id="wdkgr">

An implementation is permitted to implement an SVL set that does not overlap with the implemented NSVL set.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWVHP</sub>  
<div id="gwvhp">

When <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN requests an SVL, the PE selects an SVL according to the steps described in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN field descriptions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MMCTJ</sub>  
<div id="mmctj">

When <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN requests an NSVL, the PE selects an NSVL according to the steps described in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN field descriptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VCQBB</sub>  
<div id="vcqbb">

Where this architecture specification uses the term *Effective SVE vector length (VL)*, it means:

- SVL when the PE is in *Streaming SVE mode*.

- NSVL otherwise.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PXZTM</sub>  
<div id="pxztm">

When executing at an Exception level where VL is less than the *Maximum implemented SVE vector length*, bits VL and higher in the SVE scalable vector registers, and bits VL ÷ 8 and higher in the SVE predicate registers and FFR, are inaccessible.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YRPDH</sub>  
<div id="yrpdh">

When VL is increased, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the previously inaccessible bits that become accessible have:

- A value of zero.

- The value they had before executing at the more constrained length.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HGYPV</sub>  
<div id="hgypv">

VL might increase because of an explicit action such as writing to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN, or an implicit action such as taking an exception to an Exception level with a less constrained VL.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDLWX</sub>  
<div id="pdlwx">

When changing VL, the contents in the bits that consistently remain accessible remain the same.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KXKNK</sub>  
<div id="kxknk">

VL at Exception level ELx is 128 bits if all the following are true:

- SVE instructions are disabled or trapped at ELx, or are not available because ELx is using AArch32.

- Floating-point instructions are not trapped at ELx.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DMBPN</sub>  
<div id="dmbpn">

When taking an exception to a target Exception level, if SVE, SME, and floating-point instructions are disabled, trapped, or not available at all Exception levels below the target Exception level, for the current Security state, the SVE register state at the target Exception level is preserved.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FMWZZ</sub>  
<div id="fmwzz">

When VL is increased, steps must be taken to ensure the newly accessible area does not expose values unrelated to another body of software in a different trust or security scope. This might be achieved by, for example, ensuring that the previously inaccessible bits in the SVE Z, P, and FFR registers, and the SME ZA storage and ZT0 register, are reset to zero before they are next used.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BRMMV</sub>  
<div id="brmmv">

System software provides a maximum VL to lower-privileged software, which might further constrain the VL. However, system software must initialize and context switch values consistent with the maximum VL it provides and should not make assumptions about any smaller length that lower-privileged software is using. For example, if a hypervisor exposes a VL of 512 to a VM, that VM might choose to constrain VL to 256. The hypervisor must still save and restore 512-bit vectors to prevent leakage of values between VMs, because the VM might later raise its SVL to 512 and must not be able to observe values created by other software in the newly visible upper portion of the registers.

</div>

</div>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1">Maximum implemented SVE vector lengths</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE mode</a>.
