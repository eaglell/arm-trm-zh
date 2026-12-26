#### ​D11.2 The Guarded Control Stack

#### D11.2 The Guarded Control Stack

<div class="documents-inline-definition-list">

G <sub>THDMB</sub>  
<div id="thdmb">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> allows software to use a separate and protected stack for storing control flow information.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>KSDTT</sub>  
<div id="ksdtt">

The GCS pointer registers, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx">GCSPR_ELx</a>, are <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-5-GCSPR-EL0--Guarded-Control-Stack-Pointer-Register--EL0-?lang=en#reg_aarch64_gcspr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-5-GCSPR-EL0--Guarded-Control-Stack-Pointer-Register--EL0-?lang=en#reg_aarch64_gcspr_el0">GCSPR_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-6-GCSPR-EL1--Guarded-Control-Stack-Pointer-Register--EL1-?lang=en#reg_aarch64_gcspr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-6-GCSPR-EL1--Guarded-Control-Stack-Pointer-Register--EL1-?lang=en#reg_aarch64_gcspr_el1">GCSPR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-7-GCSPR-EL2--Guarded-Control-Stack-Pointer-Register--EL2-?lang=en#reg_aarch64_gcspr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-7-GCSPR-EL2--Guarded-Control-Stack-Pointer-Register--EL2-?lang=en#reg_aarch64_gcspr_el2">GCSPR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-8-GCSPR-EL3--Guarded-Control-Stack-Pointer-Register--EL3-?lang=en#reg_aarch64_gcspr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-8-GCSPR-EL3--Guarded-Control-Stack-Pointer-Register--EL3-?lang=en#reg_aarch64_gcspr_el3">GCSPR_EL3</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WYQWD</sub>  
<div id="wyqwd">

While executing at ELx, the Guarded Control Stack uses <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx">GCSPR_ELx</a> as the <span id="mdterm_current_gcs_pr">current GCS pointer register</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WCVQY</sub>  
<div id="wcvqy">

All <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx">GCSPR_ELx</a> are 64 bits wide and hold a virtual address in the current translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DWRNV</sub>  
<div id="dwrnv">

Each entry in the Guarded Control Stack is called a <span id="mdterm_gcs_record">GCS record</span>.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NKMHW</sub>  
<div id="nkmhw">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_record">GCS record</a> is one of the following:

- A <span id="mdterm_gcs_pr_record">GCS procedure return record</span>.

- A <span id="mdterm_gcs_er_record">GCS exception return record</span>.

- A <span id="mdterm_gcs_cap_record">GCS cap record</span>, which is one of the following:

  - <span id="mdterm_gcs_vc_record">Valid GCS cap record</span>.

  - <span id="mdterm_gcs_ipc_record">In-progress GCS cap record</span>.

- A <span id="mdterm_gcs_sw_record">GCS software record</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KDDMV</sub>  
<div id="kddmv">

The size of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record">GCS procedure return record</a> is 8 bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DNKSM</sub>  
<div id="dnksm">

Bits \[1:0\] of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record">GCS procedure return record</a> are set to `0b00`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYFJK</sub>  
<div id="kyfjk">

The size of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_er_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_er_record">GCS exception return record</a> is 32 bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZBFYT</sub>  
<div id="zbfyt">

Bits \[63:0\] of the lowest-addressed doubleword of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_er_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_er_record">GCS exception return record</a> are set to `0x0000_0000_0000_0009`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNZWB</sub>  
<div id="vnzwb">

The size of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_cap_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_cap_record">GCS cap record</a> is 8 bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QFCRR</sub>  
<div id="qfcrr">

Bits \[11:0\] of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a> are set to `0x001`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NCZGL</sub>  
<div id="nczgl">

Bits \[2:0\] of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a> are set to `0b101`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LYPBD</sub>  
<div id="lypbd">

The size of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_sw_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_sw_record">GCS software record</a> is 8 bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZXQBN</sub>  
<div id="zxqbn">

Bits \[11:0\] of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_sw_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_sw_record">GCS software record</a> are set to `0x011` and bits \[63:12\] can take any value..

</div>

</div>
