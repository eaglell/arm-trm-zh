#### ​D11.7 Guarded Control Stack
switching

#### D11.7 Guarded Control Stack switching

<div class="documents-inline-definition-list">

G <sub>XMPQT</sub>  
<div id="xmpqt">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> provides means to switch between multiple Guarded Control Stacks of an Exception level at the same Exception level, without providing direct write access to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a>.

</div>

</div>

<div class="documents-inline-definition-list">

G <sub>GTMLR</sub>  
<div id="gtmlr">

Arm expects that an individual Guarded Control Stack is used by only one PE at a time, to ensure the stack is not being updated by one PE while being used by another.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FZSVZ</sub>  
<div id="fzsvz">

When a Guarded Control Stack is not currently in use, the top entry contains a special value which indicates it is capped. The only way that the Guarded Control Stack can become uncapped is by execution of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instructions, to switch between two Guarded Control Stacks. These instructions check the cap on the incoming Guarded Control Stack and then add a cap to the outgoing Guarded Control Stack. Since there is no direct write access to the current GCS pointer register, the only way the current GCS pointer register can be made to point to the new Guarded Control Stack is using these instructions, and the checks performed by these instructions ensure that the value loaded is always pointing to a capped Guarded Control Stack. This ensures that any arbitrary location in a Guarded Control Stack cannot be switched to.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#fig_mdfig_gcs_switch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#fig_mdfig_gcs_switch">Figure D11-1</a> shows the process of how these instructions perform the switching between 2 Guarded Control Stacks.

<div id="fig_mdfig_gcs_switch" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D11-1 Guarded Control Stack switching</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6dd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6dd" alt="Guarded Control Stack switching" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GPHKD</sub>  
<div id="gphkd">

The instruction pair <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` provide means to switch between Guarded Control Stacks of the current Exception level without directly accessing <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#gcspr_elx">GCSPR_ELx</a> at the same Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>PCHQS</sub>  
<div id="pchqs">

A value of `0b000000000001` in bits \[11:0\] of a Guarded Control Stack entry is called a <span id="mdterm_valid_token">Valid cap token</span>.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>QJDCV</sub>  
<div id="qjdcv">

A GCS cap record is defined as a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a>, if bits \[63:12\] of the entry value are the same as bits \[63:12\] of the address where the entry is stored and bits \[11:0\] contain a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_valid_token" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_valid_token">Valid cap token</a>.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>ZNSQG</sub>  
<div id="znsqg">

A value of `0b101` in bits \[2:0\] of a Guarded Control Stack entry is called an <span id="mdterm_in_progress_token">In-progress cap token</span>.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>XGMLV</sub>  
<div id="xgmlv">

A GCS cap record is defined as an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a>, if bits \[63:3\] of the value are the same as bits \[63:3\] of the outgoing GCS pointer and bits \[2:0\] contain an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token">In-progress cap token</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHSGP</sub>  
<div id="qhsgp">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction performs the following functionalities in order:

1.  A doubleword is loaded from the Guarded Control Stack that is pointed to by `Xn`.

2.  If the loaded value is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a>:

    - The top entry of the Guarded Control Stack pointed to by `Xn` is overwritten with an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a>:

      - Bits \[63:3\] of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a> contain bits \[63:3\] of the outgoing GCS pointer, which is the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a>.

      - Bits \[2:0\] of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a> contain `0b101`.

    - The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a> is then updated to the following value:

      - Bits \[63:3\] are set to bits \[63:3\] of `Xn`.

      - Bits \[2:0\] are set to `0b000`.

3.  If the loaded value is not a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a>, a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception">GCS Data Check exception</a> is generated and no write is required to be performed.

4.  All observers in the shareability domain observe the load and store atomically.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PBWVT</sub>  
<div id="pbwvt">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instruction performs the following functionalities in order:

1.  A doubleword is loaded from the memory pointed by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a>.

2.  If the loaded value contains an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token">In-progress cap token</a>:

    - A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a> is written to the outgoing GCS, with the following parameters:

      - The target address of the write has:

        - Bits \[63:3\] set to bits \[63:3\] of the loaded value, minus 1.

        - Bits \[2:0\] set to `0b000`.

      - The data value written has:

        - Bits \[63:12\] set to bits \[63:12\] of the target address.

        - Bits \[11:0\] set to `0b000000000001`.

    - The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a> is incremented by the size of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_pr_record">GCS procedure return record</a>.

    - `Xn` is updated to contain:

      - Bits \[63:3\] set to bits \[63:3\] of the loaded value, minus 1.

      - Bits \[2:0\] are set to `0b000`.

3.  If the loaded value does not contain an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-7-Guarded-Control-Stack-switching?lang=en#mdterm_in_progress_token">In-progress cap token</a>, a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception">GCS Data Check exception</a> is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KFMRX</sub>  
<div id="kfmrx">

For the purpose of permission checking, and for watchpoints, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction is treated as performing both a load and a store, even if the store does not happen.

</div>

</div>

<div class="documents-inline-definition-list">

G <sub>HMJGM</sub>  
<div id="hmjgm">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> allows software to use address tagging in a Guarded Control Stack Pointer.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MGLTC</sub>  
<div id="mgltc">

While address tagging for data addresses is enabled, if the tag value in the target address register of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction is not same as the tag value in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_vc_record">Valid GCS cap record</a>, the comparison as part of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction will cause a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception">GCS Data Check exception</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MBHFS</sub>  
<div id="mbhfs">

While address tagging for data addresses is enabled, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_gcs_ipc_record">In-progress GCS cap record</a> stored by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction will contain any tag value that is present in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XWQDB</sub>  
<div id="xwqdb">

All restrictions that are applicable to usage of the atomic instructions are also applicable to the usage of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DDFMX</sub>  
<div id="ddfmx">

For example, the memory types for which it is architecturally guaranteed that the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> `Xn` instruction will be atomic are:

- Inner Shareable, Inner Write-Back, Outer Write-Back Normal memory.

- Outer Shareable, Inner Write-Back, Outer Write-Back Normal memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PTCXM</sub>  
<div id="ptcxm">

For the purpose of exception prioritization, a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-9-Guarded-Control-Stack-exceptions?lang=en#mdterm_gcs_data_check_exception">GCS Data Check exception</a> from a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instruction is considered to be caused by the load that is part of the same <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XTZVS</sub>  
<div id="xtzvs">

For the purpose of prioritizing exceptions and debug events, all exceptions and debug events due to load part of a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instruction are higher priority than exceptions and debug events due to store part of the same <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> `Xn` instruction.

> #### Note
>
> This is a stricter requirement when compared to most of other instructions that cause multiple single copy atomic accesses where the priority is not architecturally defined. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state">Prioritization of Synchronous exceptions taken to AArch64 state</a> for more information.

</div>

</div>
