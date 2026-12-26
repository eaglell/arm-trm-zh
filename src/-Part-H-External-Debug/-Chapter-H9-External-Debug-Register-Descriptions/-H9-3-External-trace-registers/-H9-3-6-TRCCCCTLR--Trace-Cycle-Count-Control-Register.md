##### ​H9.3.6
TRCCCCTLR, Trace Cycle Count Control Register

##### H9.3.6 TRCCCCTLR, Trace Cycle Count Control Register

The TRCCCCTLR characteristics are:

Purpose  
Set the threshold value for cycle counting.

<!-- -->

Configuration  
External register TRCCCCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-16-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_aarch64_trcccctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-16-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_aarch64_trcccctlr">TRCCCCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR0.TRCCCI == `'1'`. Otherwise, direct accesses to TRCCCCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCCCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcccctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a8e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a8e" />

</div>

<span id="field_ext_trcccctlr_fieldset_0_reserved">Bits \[31:12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcccctlr_fieldset_0_threshold">THRESHOLD, bits \[11:0\]</span>  
Sets the threshold value for instruction trace cycle counting.

The minimum threshold value that can be programmed into THRESHOLD is given in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-36-TRCIDR3--Trace-ID-Register-3?lang=en#reg_ext_trcidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-36-TRCIDR3--Trace-ID-Register-3?lang=en#reg_ext_trcidr3">TRCIDR3</a>.CCITMIN. If the THRESHOLD value is smaller than the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-36-TRCIDR3--Trace-ID-Register-3?lang=en#reg_ext_trcidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-36-TRCIDR3--Trace-ID-Register-3?lang=en#reg_ext_trcidr3">TRCIDR3</a>.CCITMIN then the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>. That is, cycle counts might or might not be included in the trace and the cycle count threshold is not known.

Writing a value of zero when <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.CCI enables instruction trace cycle counting results in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. That is, cycle counts might or might not be included in the trace and the cycle count threshold is not known.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCCCCTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.CCI == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCCCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x038`    | TRCCCCTLR    |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
