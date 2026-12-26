##### ​H9.3.51
TRCPDSR, Trace PowerDown Status Register

##### H9.3.51 TRCPDSR, Trace PowerDown Status Register

The TRCPDSR characteristics are:

Purpose  
Indicates the power status of the trace unit.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPDSR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCPDSR is a 32-bit register.

###### Field descriptions

<div id="ext_trcpdsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a332?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a332" />

</div>

<span id="field_ext_trcpdsr_fieldset_0_reserved">Bits \[31:6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcpdsr_fieldset_0_oslk">OSLK, bit \[5\]</span>  
OS Lock Status.

| **OSLK** | **Meaning**              |
|----------|--------------------------|
| `'0'`    | The OS Lock is unlocked. |
| `'1'`    | The OS Lock is locked.   |

> #### Note
>
> This field indicates the state of the PE OS Lock.

<!-- -->

<span id="field_ext_TRCPDSR_fieldset_0_Reserved">Bits \[4:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcpdsr_fieldset_0_stickypd">STICKYPD, bit \[1\]</span>  
Sticky powerdown status. Indicates whether the trace register state is valid.

| **STICKYPD** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`        | The state of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr">TRCOSLSR</a> and the trace registers are valid.          |
| `'1'`        | The state of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr">TRCOSLSR</a> and the trace registers might not be valid. |

This field is set to 1 if the power to the trace unit core power domain is removed and the trace unit register state is not valid.

The STICKYPD field is read-sensitive. On a read of the TRCPDSR, this field is cleared to 0 after the register has been read.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is RC/WI.

<!-- -->

<span id="field_ext_trcpdsr_fieldset_0_power">POWER, bit \[0\]</span>  
Power Status.

| **POWER** | **Meaning**                                                                                                                         |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | The trace unit core power domain is not powered. All trace unit registers are not accessible and they all return an error response. |
| `'1'`     | The trace unit core power domain is powered. Trace unit registers are accessible.                                                   |

Access to this field is RAO/WI.

###### Accessing TRCPDSR

External debugger accesses to this register are unaffected by the OS Lock.

TRCPDSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x314`    | TRCPDSR      |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
