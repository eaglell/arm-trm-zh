##### ​D24.10.15
CNTKCTL_EL1, Counter-timer Kernel Control Register

##### D24.10.15 CNTKCTL_EL1, Counter-timer Kernel Control Register

The CNTKCTL_EL1 characteristics are:

Purpose  
When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this register does not cause any event stream from the virtual counter to be generated, and does not control access to the counters and timers. The access to counters and timers at EL0 is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2">CNTHCTL_EL2</a>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe">FEAT_VHE</a> is not implemented, or when the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, this register controls the generation of an event stream from the virtual counter, and access from EL0 to the physical counter, virtual counter, EL1 physical timers, and the virtual timer.

<!-- -->

Configuration  
AArch64 System register CNTKCTL_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-15-CNTKCTL--Counter-timer-Kernel-Control-register?lang=en#reg_aarch32_cntkctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-15-CNTKCTL--Counter-timer-Kernel-Control-register?lang=en#reg_aarch32_cntkctl">CNTKCTL[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTKCTL_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTKCTL_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntkctl_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8994f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8994f" />

</div>

<span id="field_aarch64_cntkctl_el1_fieldset_0_reserved">Bits \[63:20\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_cntpmask">CNTPMASK, bit \[19\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_cntpmask_cntpmask">When FEAT_RME is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_cntpmask_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_cntvmask">CNTVMASK, bit \[18\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_cntvmask_cntvmask">When FEAT_RME is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_cntvmask_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_evntis">EVNTIS, bit \[17\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_evntis_evntis">When FEAT_ECV is implemented:</span>  
Controls the scale of the generation of the event stream.

| **EVNTIS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | The CNTKCTL_EL1.EVNTI field applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>\[15:0\]. |
| `'1'`      | The CNTKCTL_EL1.EVNTI field applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>\[23:8\]. |

This control applies regardless of the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2">CNTHCTL_EL2</a>.ECV bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_evntis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1nvvct">EL1NVVCT, bit \[16\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1nvvct_el1nvvct">When FEAT_ECV is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1nvvct_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1nvpct">EL1NVPCT, bit \[15\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1nvpct_el1nvpct">When FEAT_ECV is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1nvpct_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1tvct">EL1TVCT, bit \[14\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1tvct_el1tvct">When FEAT_ECV is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1tvct_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1tvt">EL1TVT, bit \[13\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1tvt_el1tvt">When FEAT_ECV is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1tvt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_ecv">ECV, bit \[12\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_ecv_ecv">When FEAT_ECV is implemented and FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_ecv_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1pten">EL1PTEN, bit \[11\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1pten_el1pten">When FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1pten_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cntkctl_el1_fieldset_0_el1pcten">EL1PCTEN, bit \[10\]</span>  
<span id="field_aarch64_cntkctl_el1_fieldset_0_el1pcten_el1pcten">When FEAT_NV2p1 is implemented:</span>  
Reserved for software use in nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_cntkctl_el1_fieldset_0_el1pcten_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_el0pten">EL0PTEN, bit \[9\]</span>  
Traps EL0 accesses to the physical timer registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, as follows:

- In AArch64 state, the following registers are trapped and reported using EC syndrome value `0x18`:
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-16-CNTP-CTL-EL0--Counter-timer-Physical-Timer-Control-Register?lang=en#reg_aarch64_cntp_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-16-CNTP-CTL-EL0--Counter-timer-Physical-Timer-Control-Register?lang=en#reg_aarch64_cntp_ctl_el0">CNTP_CTL_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-17-CNTP-CVAL-EL0--Counter-timer-Physical-Timer-CompareValue-Register?lang=en#reg_aarch64_cntp_cval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-17-CNTP-CVAL-EL0--Counter-timer-Physical-Timer-CompareValue-Register?lang=en#reg_aarch64_cntp_cval_el0">CNTP_CVAL_EL0</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-18-CNTP-TVAL-EL0--Counter-timer-Physical-Timer-TimerValue-Register?lang=en#reg_aarch64_cntp_tval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-18-CNTP-TVAL-EL0--Counter-timer-Physical-Timer-TimerValue-Register?lang=en#reg_aarch64_cntp_tval_el0">CNTP_TVAL_EL0</a>.
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-16-CNTP-CTL--Counter-timer-Physical-Timer-Control-register?lang=en#reg_aarch32_cntp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-16-CNTP-CTL--Counter-timer-Physical-Timer-Control-register?lang=en#reg_aarch32_cntp_ctl">CNTP_CTL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-17-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue-register?lang=en#reg_aarch32_cntp_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-17-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue-register?lang=en#reg_aarch32_cntp_cval">CNTP_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-18-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue-register?lang=en#reg_aarch32_cntp_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-18-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue-register?lang=en#reg_aarch32_cntp_tval">CNTP_TVAL</a>.

| **EL0PTEN** | **Meaning**                                                      |
|-------------|------------------------------------------------------------------|
| `'0'`       | EL0 accesses to the physical timer registers are trapped to EL1. |
| `'1'`       | This control does not cause any instructions to be trapped.      |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_el0vten">EL0VTEN, bit \[8\]</span>  
Traps EL0 accesses to the virtual timer registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, as follows:

- In AArch64 state, accesses to the following registers are trapped and reported using EC syndrome value `0x18`:
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-26-CNTV-CVAL-EL0--Counter-timer-Virtual-Timer-CompareValue-Register?lang=en#reg_aarch64_cntv_cval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-26-CNTV-CVAL-EL0--Counter-timer-Virtual-Timer-CompareValue-Register?lang=en#reg_aarch64_cntv_cval_el0">CNTV_CVAL_EL0</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-27-CNTV-TVAL-EL0--Counter-timer-Virtual-Timer-TimerValue-Register?lang=en#reg_aarch64_cntv_tval_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-27-CNTV-TVAL-EL0--Counter-timer-Virtual-Timer-TimerValue-Register?lang=en#reg_aarch64_cntv_tval_el0">CNTV_TVAL_EL0</a>.
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped using EC syndrome value `0x04`:
  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-21-CNTV-CTL--Counter-timer-Virtual-Timer-Control-register?lang=en#reg_aarch32_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-21-CNTV-CTL--Counter-timer-Virtual-Timer-Control-register?lang=en#reg_aarch32_cntv_ctl">CNTV_CTL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval">CNTV_CVAL</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-23-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue-register?lang=en#reg_aarch32_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-23-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue-register?lang=en#reg_aarch32_cntv_tval">CNTV_TVAL</a>.

| **EL0VTEN** | **Meaning**                                                 |
|-------------|-------------------------------------------------------------|
| `'0'`       | EL0 accesses to the virtual timer registers are trapped.    |
| `'1'`       | This control does not cause any instructions to be trapped. |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_evnti">EVNTI, bits \[7:4\]</span>  
Selects which bit of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>, as seen from EL1, is the trigger for the event stream generated from that counter when that stream is enabled.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> is implemented, and CNTKCTL_EL1.EVNTIS is 1, this field selects a trigger bit in the range 8 to 23 of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>.

Otherwise, this field selects a trigger bit in the range 0 to 15 of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_evntdir">EVNTDIR, bit \[3\]</span>  
Controls which transition of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> trigger bit, as seen from EL1 and defined by EVNTI, generates an event when the event stream is enabled.

| **EVNTDIR** | **Meaning**                                               |
|-------------|-----------------------------------------------------------|
| `'0'`       | A 0 to 1 transition of the trigger bit triggers an event. |
| `'1'`       | A 1 to 0 transition of the trigger bit triggers an event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_evnten">EVNTEN, bit \[2\]</span>  
When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vhe">FEAT_VHE</a> is not implemented, or the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, enables the generation of an event stream from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> as seen from EL1.

| **EVNTEN** | **Meaning**                |
|------------|----------------------------|
| `'0'`      | Disables the event stream. |
| `'1'`      | Enables the event stream.  |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this control does not enable the event stream.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_el0vcten">EL0VCTEN, bit \[1\]</span>  
Traps EL0 accesses to the frequency register and virtual counter registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, as follows:

- In AArch64 state, accesses to the following registers are trapped and reported using EC syndrome value `0x18`:
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-29-CNTVCTSS-EL0--Counter-timer-Self-Synchronized-Virtual-Count-Register?lang=en#reg_aarch64_cntvctss_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-29-CNTVCTSS-EL0--Counter-timer-Self-Synchronized-Virtual-Count-Register?lang=en#reg_aarch64_cntvctss_el0">CNTVCTSS_EL0</a>.
  - If CNTKCTL_EL1.EL0PCTEN is 0, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0">CNTFRQ_EL0</a>.
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> and if CNTKCTL_EL1.EL0PCTEN is 0, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq">CNTFRQ</a>.

| **EL0VCTEN** | **Meaning**                                                                       |
|--------------|-----------------------------------------------------------------------------------|
| `'0'`        | EL0 accesses to the frequency register and virtual counter registers are trapped. |
| `'1'`        | This control does not cause any instructions to be trapped.                       |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntkctl_el1_fieldset_0_el0pcten">EL0PCTEN, bit \[0\]</span>  
Traps EL0 accesses to the frequency register and physical counter register to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, as follows:

- In AArch64 state, the following registers are trapped and reported using EC syndrome value `0x18`:
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a>
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-20-CNTPCTSS-EL0--Counter-timer-Self-Synchronized-Physical-Count-Register?lang=en#reg_aarch64_cntpctss_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-20-CNTPCTSS-EL0--Counter-timer-Self-Synchronized-Physical-Count-Register?lang=en#reg_aarch64_cntpctss_el0">CNTPCTSS_EL0</a>
  - If CNTKCTL_EL1.EL0VCTEN is 0, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0">CNTFRQ_EL0</a>.
- In AArch32 state, MCR or MRC accesses the following registers are trapped and reported using EC syndrome value `0x03`, MCRR or MRRC accesses are trapped and reported using EC syndrome value `0x04`:
  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct">CNTPCT</a> and if CNTKCTL_EL1.EL0VCTEN is 0, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq">CNTFRQ</a>.

| **EL0PCTEN** | **Meaning**                                                                       |
|--------------|-----------------------------------------------------------------------------------|
| `'0'`        | EL0 accesses to the frequency register and physical counter register are trapped. |
| `'1'`        | This control does not cause any instructions to be trapped.                       |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this control does not cause any instructions to be trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTKCTL_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `CNTKCTL_EL1` or `CNTKCTL_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTKCTL_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1110'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        X{64}(t) = DirectReadCNTKCTL_EL1();
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = CNTHCTL_EL2_VHE(DirectReadCNTHCTL_EL2());
        else
            X{64}(t) = DirectReadCNTKCTL_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTKCTL_EL1();
    end;

###### `MSR CNTKCTL_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1110'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        DirectWriteCNTKCTL_EL1(X{64}(t));
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteCNTHCTL_EL2(CNTHCTL_EL2_VHE(X{64}(t)));
        else
            DirectWriteCNTKCTL_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTKCTL_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, CNTKCTL_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1110'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadCNTKCTL_EL1();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadCNTKCTL_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR CNTKCTL_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1110'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteCNTKCTL_EL1(X{64}(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteCNTKCTL_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;
