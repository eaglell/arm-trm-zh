##### ​D6.4.1 The external Trace Buffer debug
component

##### D6.4.1 The external Trace Buffer debug component

<div class="documents-inline-definition-list">

R <sub>RGHMG</sub>  
<div id="rghmg">

The <span id="mdterm_trbe_ext_view">external Trace Buffer debug component</span> is defined by the external views of all of the following:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-2-TRBBASER-EL1--Trace-Buffer-Base-Address-Register?lang=en#reg_ext_trbbaser_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-2-TRBBASER-EL1--Trace-Buffer-Base-Address-Register?lang=en#reg_ext_trbbaser_el1">TRBBASER_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-14-TRBIDR-EL1--Trace-Buffer-ID-Register?lang=en#reg_ext_trbidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-14-TRBIDR-EL1--Trace-Buffer-ID-Register?lang=en#reg_ext_trbidr_el1">TRBIDR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1">TRBMAR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a>, if implemented.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-29-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_ext_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-29-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_ext_trbptr_el1">TRBPTR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-30-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register?lang=en#reg_ext_trbsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-30-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register?lang=en#reg_ext_trbsr_el1">TRBSR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-31-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_ext_trbtrg_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-31-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_ext_trbtrg_el1">TRBTRG_EL1</a>.

- Trace Buffer Management Registers, if implemented.

Where applicable, the external views are mapped to the equivalent System registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LSZMG</sub>  
<div id="lszmg">

The Trace Buffer Management Registers are those with offsets ranging from `0xF00` through `0xFFC`, as defined by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance?lang=en#cihcdhda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance?lang=en#cihcdhda">Management registers and CoreSight compliance</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QSMXY</sub>  
<div id="qsmxy">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#mdterm_trbe_ext_view" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#mdterm_trbe_ext_view">external Trace Buffer debug component</a> is a separate component in the external debug interface.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DCWTT</sub>  
<div id="dcwtt">

An external access to a *Trace Buffer Unit* register might return an error response if one or more of the following apply:

Off  
The Core power domain is powered down or is in low-power state where the registers cannot be accessed.

DLK  
<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> is implemented and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == TRUE. The OS Double Lock is locked.

> #### Note
>
> The implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> in an Armv9 implementation is prohibited.

OSLK  
<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1">OSLSR_EL1</a>.OSLK is `0b1`. The OS Lock is locked.

ETBAD  
<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-735-AllowExternalTraceBufferAccess?lang=en#asl_func_allowexternaltracebufferaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-735-AllowExternalTraceBufferAccess?lang=en#asl_func_allowexternaltracebufferaccess_1"><code>AllowExternalTraceBufferAccess</code></a> == FALSE for the access. The access is disabled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.ETBAD.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MXBCY</sub>  
<div id="mxbcy">

For reserved accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#mdterm_trbe_ext_view" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#mdterm_trbe_ext_view">external Trace Buffer debug component</a>:

- If the Core power domain is powered down or is in a low-power state where the registers cannot be accessed, then the access returns an error response.

- Otherwise:

  - For addresses in the range `0xF00` through `0xFFC`, the access is RES0H.

  - For all other addresses, if any of the following conditions apply, then the access is either RES0H or returns an error response:

    DLK  
    <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> is implemented and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == TRUE. The OS Double Lock is locked.

    > #### Note
    >
    > The implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> in an Armv9 implementation is prohibited.

    OSLK  
    <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1">OSLSR_EL1</a>.OSLK is `0b1`. The OS Lock is locked.

    ETBAD  
    <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-735-AllowExternalTraceBufferAccess?lang=en#asl_func_allowexternaltracebufferaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-735-AllowExternalTraceBufferAccess?lang=en#asl_func_allowexternaltracebufferaccess_1"><code>AllowExternalTraceBufferAccess</code></a> == FALSE for the access. The access is disabled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.ETBAD.

    Otherwise, the access is RES0H.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RFYXF</sub>  
<div id="rfyxf">

For more information on reserved accesses, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc">Access requirements for reserved and unallocated registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZTKSS</sub>  
<div id="ztkss">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#tbl_ext_trace_buf_debug_registers_table" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-4-Trace-buffer-External-mode/-D6-4-1-The-external-Trace-Buffer-debug-component?lang=en#tbl_ext_trace_buf_debug_registers_table">Table D6-4</a> shows the external Trace Buffer debug register map.

<div>

| Offset  | Name                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Description                               | Access |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|--------|
| `0x000` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-2-TRBBASER-EL1--Trace-Buffer-Base-Address-Register?lang=en#reg_ext_trbbaser_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-2-TRBBASER-EL1--Trace-Buffer-Base-Address-Register?lang=en#reg_ext_trbbaser_el1">TRBBASER_EL1</a>          | Trace Buffer Base Address Register        | RW     |
| `0x008` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-29-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_ext_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-29-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_ext_trbptr_el1">TRBPTR_EL1</a>                | Trace Buffer Write Pointer Register       | RW     |
| `0x010` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a> | Trace Buffer Limit Address Register       | RW     |
| `0x018` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-30-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register?lang=en#reg_ext_trbsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-30-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register?lang=en#reg_ext_trbsr_el1">TRBSR_EL1</a>                 | Trace Buffer Status/syndrome Register     | RW     |
| `0x020` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-31-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_ext_trbtrg_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-31-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_ext_trbtrg_el1">TRBTRG_EL1</a>            | Trace Buffer Trigger Counter Register     | RW     |
| `0x028` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1">TRBMAR_EL1</a>          | Trace Buffer Memory Attribute Register    | RW     |
| `0x030` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-14-TRBIDR-EL1--Trace-Buffer-ID-Register?lang=en#reg_ext_trbidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-14-TRBIDR-EL1--Trace-Buffer-ID-Register?lang=en#reg_ext_trbidr_el1">TRBIDR_EL1</a>                                      | Trace Buffer ID Register                  | RO     |
| `0x038` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-7-TRBCR--Trace-Buffer-Control-Register?lang=en#reg_ext_trbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-7-TRBCR--Trace-Buffer-Control-Register?lang=en#reg_ext_trbcr">TRBCR</a>                                                       | Trace Buffer Control Register             | RW     |
| `0x040` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-20-TRBMPAM-EL1--Trace-Buffer-MPAM-Configuration-Register?lang=en#reg_ext_trbmpam_el1">TRBMPAM_EL1</a> | Trace Buffer MPAM Configuration Register  | RW     |
| `0xF00` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-15-TRBITCTRL--Integration-Mode-Control-Register?lang=en#reg_ext_trbitctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-15-TRBITCTRL--Integration-Mode-Control-Register?lang=en#reg_ext_trbitctrl">TRBITCTRL</a>                         | Integration Mode Control Register         | RW     |
| `0xFA8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-8-TRBDEVAFF--Device-Affinity-Register?lang=en#reg_ext_trbdevaff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-8-TRBDEVAFF--Device-Affinity-Register?lang=en#reg_ext_trbdevaff">TRBDEVAFF</a>                                             | Device Affinity Register                  | RO     |
| `0xFB0` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar">TRBLAR</a>                                                                  | Lock Access Register                      | WO     |
| `0xFB4` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-18-TRBLSR--Lock-Status-Register?lang=en#reg_ext_trblsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-18-TRBLSR--Lock-Status-Register?lang=en#reg_ext_trblsr">TRBLSR</a>                                                                  | Lock Status Register                      | RO     |
| `0xFB8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-1-TRBAUTHSTATUS--Authentication-Status-Register?lang=en#reg_ext_trbauthstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-1-TRBAUTHSTATUS--Authentication-Status-Register?lang=en#reg_ext_trbauthstatus">TRBAUTHSTATUS</a>             | Authentication Status Register            | RO     |
| `0xFBC` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-9-TRBDEVARCH--Trace-Buffer-Device-Architecture-Register?lang=en#reg_ext_trbdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-9-TRBDEVARCH--Trace-Buffer-Device-Architecture-Register?lang=en#reg_ext_trbdevarch">TRBDEVARCH</a>      | Trace Buffer Device Architecture Register | RO     |
| `0xFC0` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-12-TRBDEVID2--Device-Configuration-Register-2?lang=en#reg_ext_trbdevid2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-12-TRBDEVID2--Device-Configuration-Register-2?lang=en#reg_ext_trbdevid2">TRBDEVID2</a>                             | Device Configuration Register 2           | RO     |
| `0xFC4` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-11-TRBDEVID1--Device-Configuration-Register-1?lang=en#reg_ext_trbdevid1">TRBDEVID1</a>                             | Device Configuration Register 1           | RO     |
| `0xFC8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-10-TRBDEVID--Device-Configuration-Register?lang=en#reg_ext_trbdevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-10-TRBDEVID--Device-Configuration-Register?lang=en#reg_ext_trbdevid">TRBDEVID</a>                                      | Device Configuration Register             | RO     |
| `0xFCC` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-13-TRBDEVTYPE--Device-Type-Register?lang=en#reg_ext_trbdevtype" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-13-TRBDEVTYPE--Device-Type-Register?lang=en#reg_ext_trbdevtype">TRBDEVTYPE</a>                                              | Device Type Register                      | RO     |
| `0xFD0` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4">TRBPIDR4</a>                        | Peripheral Identification Register 4      | RO     |
| `0xFD4` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-26-TRBPIDR5--Peripheral-Identification-Register-5?lang=en#reg_ext_trbpidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-26-TRBPIDR5--Peripheral-Identification-Register-5?lang=en#reg_ext_trbpidr5">TRBPIDR5</a>                        | Peripheral Identification Register 5      | RO     |
| `0xFD8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-27-TRBPIDR6--Peripheral-Identification-Register-6?lang=en#reg_ext_trbpidr6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-27-TRBPIDR6--Peripheral-Identification-Register-6?lang=en#reg_ext_trbpidr6">TRBPIDR6</a>                        | Peripheral Identification Register 6      | RO     |
| `0xFDC` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-28-TRBPIDR7--Peripheral-Identification-Register-7?lang=en#reg_ext_trbpidr7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-28-TRBPIDR7--Peripheral-Identification-Register-7?lang=en#reg_ext_trbpidr7">TRBPIDR7</a>                        | Peripheral Identification Register 7      | RO     |
| `0xFE0` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0">TRBPIDR0</a>                        | Peripheral Identification Register 0      | RO     |
| `0xFE4` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1">TRBPIDR1</a>                        | Peripheral Identification Register 1      | RO     |
| `0xFE8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2">TRBPIDR2</a>                        | Peripheral Identification Register 2      | RO     |
| `0xFEC` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-24-TRBPIDR3--Peripheral-Identification-Register-3?lang=en#reg_ext_trbpidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-24-TRBPIDR3--Peripheral-Identification-Register-3?lang=en#reg_ext_trbpidr3">TRBPIDR3</a>                        | Peripheral Identification Register 3      | RO     |
| `0xFF0` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-3-TRBCIDR0--Component-Identification-Register-0?lang=en#reg_ext_trbcidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-3-TRBCIDR0--Component-Identification-Register-0?lang=en#reg_ext_trbcidr0">TRBCIDR0</a>                            | Component Identification Register 0       | RO     |
| `0xFF4` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-4-TRBCIDR1--Component-Identification-Register-1?lang=en#reg_ext_trbcidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-4-TRBCIDR1--Component-Identification-Register-1?lang=en#reg_ext_trbcidr1">TRBCIDR1</a>                            | Component Identification Register 1       | RO     |
| `0xFF8` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-5-TRBCIDR2--Component-Identification-Register-2?lang=en#reg_ext_trbcidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-5-TRBCIDR2--Component-Identification-Register-2?lang=en#reg_ext_trbcidr2">TRBCIDR2</a>                            | Component Identification Register 2       | RO     |
| `0xFFC` | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-6-TRBCIDR3--Component-Identification-Register-3?lang=en#reg_ext_trbcidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-6-TRBCIDR3--Component-Identification-Register-3?lang=en#reg_ext_trbcidr3">TRBCIDR3</a>                            | Component Identification Register 3       | RO     |

Table D6-4 Summary of external Trace Buffer debug registers

</div>

</div>

</div>
