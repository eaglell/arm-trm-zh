##### ​D19.5.1 Manual injection of Branch
records

##### D19.5.1 Manual injection of Branch records

<div class="documents-inline-definition-list">

I <sub>DXNLX</sub>  
<div id="dxnlx">

The Branch Record Buffer Extension supports the ability to Manually create <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch records</a> and inject them in to the Branch record buffer storage. The primary purpose of the injection functionality is to support the restore of the Branch record buffer storage contents, particularly during software context switch events, including migration of software between PEs. The Branch record buffer storage contents are read out using direct reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1">BRBSRC&lt;n&gt;_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1">BRBTGT&lt;n&gt;_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-5-BRBINF-n--EL1--Branch-Record-Buffer-Information-Register--n---n---0---63?lang=en#reg_aarch64_brbinfn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-5-BRBINF-n--EL1--Branch-Record-Buffer-Information-Register--n---n---0---63?lang=en#reg_aarch64_brbinfn_el1">BRBINF&lt;n&gt;_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FYXNL</sub>  
<div id="fyxnl">

The Branch Record Injection data registers are:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-8-BRBSRCINJ-EL1--Branch-Record-Buffer-Source-Address-Injection-Register?lang=en#reg_aarch64_brbsrcinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-8-BRBSRCINJ-EL1--Branch-Record-Buffer-Source-Address-Injection-Register?lang=en#reg_aarch64_brbsrcinj_el1">BRBSRCINJ_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-10-BRBTGTINJ-EL1--Branch-Record-Buffer-Target-Address-Injection-Register?lang=en#reg_aarch64_brbtgtinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-10-BRBTGTINJ-EL1--Branch-Record-Buffer-Target-Address-Injection-Register?lang=en#reg_aarch64_brbtgtinj_el1">BRBTGTINJ_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1">BRBINFINJ_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FJHMP</sub>  
<div id="fjhmp">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> injection consists of creating a single <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> using direct writes to the Branch Record Injection data registers, then injecting the record into the Branch record buffer storage using `BRB INJ`. This process injects a single <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> as the youngest entry in the Branch record buffer storage. This process is repeated for each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> to be added to the Branch record buffer storage.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BCZRK</sub>  
<div id="bczrk">

When `BRB INJ` is executed outside of a BRBE Prohibited region, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> is injected and it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the cycle count value in the next <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> to be generated is Branch cycle count not known.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVDNN</sub>  
<div id="xvdnn">

When `BRB INJ` is executed inside a BRBE Prohibited region, the contents of the Branch Record Injection data registers are used to create a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> which is added to the Branch record buffer storage as the youngest entry.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SMBVK</sub>  
<div id="smbvk">

When a `BRB INJ` instruction is executed inside a BRBE Prohibited region and the contents of the Branch Record Injection data registers indicates an invalid record, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> is injected to the Branch record buffer. An invalid record is one with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1">BRBINFINJ_EL1</a>.VALID set to `0b00`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HNCSX</sub>  
<div id="hncsx">

For a `BRB INJ` instruction, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> is injected to the Branch record buffer when all of the following are true:

- The `BRB INJ` instruction is executed inside a BRBE Prohibited region.

- The contents of the Branch Record Injection data registers indicates a valid record.

- The other contents of the Branch Record Injection data registers indicate an incorrectly formatted record.

If a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> is injected, then the contents of the Branch record are <span class="small">CONSTRAINED UNPREDICTABLE</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JLVPS</sub>  
<div id="jlvps">

An example of an incorrectly formatted record is one where <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1">BRBINFINJ_EL1</a>.VALID is `0b01` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-6-BRBINFINJ-EL1--Branch-Record-Buffer-Information-Injection-Register?lang=en#reg_aarch64_brbinfinj_el1">BRBINFINJ_EL1</a>.MPRED is `0b1`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PWKFJ</sub>  
<div id="pwkfj">

Execution of `BRB INJ` does not require explicit synchronization to use the result of direct writes to the Branch Record Injection data registers in program order before `BRB INJ`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TVDMK</sub>  
<div id="tvdmk">

The creation of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D19-The-Branch-Record-Buffer-Extension/-D19-1-About-the-Branch-Record-Buffer-Extension/-D19-1-1-Branch-records?lang=en#brbe_branch_record">Branch record</a> as a result of execution of `BRB INJ` does not use the result of direct writes to the Branch Record Injection data registers in program order after `BRB INJ`. Explicit synchronization is not required to ensure this ordering. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LKDTJ</sub>  
<div id="lkdtj">

After the execution of `BRB INJ`, the contents of the Branch Record Injection data registers are <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CPBKF</sub>  
<div id="cpbkf">

Changes to the BRB registers are subject to the rules for synchronization for System registers. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.

</div>

</div>
