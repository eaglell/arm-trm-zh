#### ​D8.13 Virtualization Host Extensions

#### D8.13 Virtualization Host Extensions

<div class="documents-inline-definition-list">

I <sub>QJTJN</sub>  
<div id="qjtjn">

Virtualization Host Extensions provide enhanced support for a Type 2 virtualization solution, where there is a Host OS that is either more privileged than the hypervisor or is the hypervisor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJSDF</sub>  
<div id="sjsdf">

All statements in this chapter require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe">FEAT_VHE</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CSTLG</sub>  
<div id="cstlg">

If and only if an implementation includes EL2 using AArch64, then Virtualization Host Extensions, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe">FEAT_VHE</a>, can apply.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GNLPT</sub>  
<div id="gnlpt">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe">FEAT_VHE</a> adds all of the following state:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H configuration bit.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a> register, which has the same format and contents as the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a> register.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a> register, which has the same format and contents as the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-218-TTBR1-EL1--Translation-Table-Base-Register-1--EL1-?lang=en#reg_aarch64_ttbr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-218-TTBR1-EL1--Translation-Table-Base-Register-1--EL1-?lang=en#reg_aarch64_ttbr1_el1">TTBR1_EL1</a> register.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-9-CNTHV-CTL-EL2--Counter-timer-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthv_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-9-CNTHV-CTL-EL2--Counter-timer-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthv_ctl_el2">CNTHV_CTL_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-10-CNTHV-CVAL-EL2--Counter-timer-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthv_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-10-CNTHV-CVAL-EL2--Counter-timer-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthv_cval_el2">CNTHV_CVAL_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-11-CNTHV-TVAL-EL2--Counter-timer-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthv_tval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-11-CNTHV-TVAL-EL2--Counter-timer-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthv_tval_el2">CNTHV_TVAL_EL2</a> registers, which have the same format and contents as the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-26-CNTV-CVAL-EL0--Counter-timer-Virtual-Timer-CompareValue-Register?lang=en#reg_aarch64_cntv_cval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-26-CNTV-CVAL-EL0--Counter-timer-Virtual-Timer-CompareValue-Register?lang=en#reg_aarch64_cntv_cval_el0">CNTV_CVAL_EL0</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-27-CNTV-TVAL-EL0--Counter-timer-Virtual-Timer-TimerValue-Register?lang=en#reg_aarch64_cntv_tval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-27-CNTV-TVAL-EL0--Counter-timer-Virtual-Timer-TimerValue-Register?lang=en#reg_aarch64_cntv_tval_el0">CNTV_TVAL_EL0</a> registers, respectively.

- An EL2 virtual timer with all of the following properties:

  - It is accessed using the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-9-CNTHV-CTL-EL2--Counter-timer-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthv_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-9-CNTHV-CTL-EL2--Counter-timer-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthv_ctl_el2">CNTHV_CTL_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-10-CNTHV-CVAL-EL2--Counter-timer-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthv_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-10-CNTHV-CVAL-EL2--Counter-timer-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthv_cval_el2">CNTHV_CVAL_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-11-CNTHV-TVAL-EL2--Counter-timer-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthv_tval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-11-CNTHV-TVAL-EL2--Counter-timer-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthv_tval_el2">CNTHV_TVAL_EL2</a> registers.

  - The virtual offset is treated as 0.

</div>

</div>
