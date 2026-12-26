##### ​H9.3.70
TRCSTALLCTLR, Trace Stall Control Register

##### H9.3.70 TRCSTALLCTLR, Trace Stall Control Register

The TRCSTALLCTLR characteristics are:

Purpose  
Enables trace unit functionality that prevents trace unit buffer overflows.

<!-- -->

Configuration  
External register TRCSTALLCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-61-TRCSTALLCTLR--Trace-Stall-Control-Register?lang=en#reg_aarch64_trcstallctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-61-TRCSTALLCTLR--Trace-Stall-Control-Register?lang=en#reg_aarch64_trcstallctlr">TRCSTALLCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR3.STALLCTL == `'1'`. Otherwise, direct accesses to TRCSTALLCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSTALLCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcstallctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c0c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c0c" />

</div>

<span id="field_ext_trcstallctlr_fieldset_0_reserved">Bits \[31:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcstallctlr_fieldset_0_nooverflow">NOOVERFLOW, bit \[13\]</span>  
<span id="field_ext_trcstallctlr_fieldset_0_nooverflow_nooverflow">When TRCIDR3.NOOVERFLOW == `'1'`:</span>  
Trace overflow prevention.

| **NOOVERFLOW** | **Meaning**                                        |
|----------------|----------------------------------------------------|
| `'0'`          | Trace unit buffer overflow prevention is disabled. |
| `'1'`          | Trace unit buffer overflow prevention is enabled.  |

> #### Note
>
> Enabling this feature might cause a significant performance impact.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcstallctlr_fieldset_0_nooverflow_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRCSTALLCTLR_fieldset_0_Reserved">Bits \[12:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcstallctlr_fieldset_0_istall">ISTALL, bit \[8\]</span>  
Instruction stall control. Controls if a trace unit can stall the PE when the trace buffer space is less than LEVEL.

| **ISTALL** | **Meaning**                           |
|------------|---------------------------------------|
| `'0'`      | The trace unit must not stall the PE. |
| `'1'`      | The trace unit can stall the PE.      |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[7:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcstallctlr_fieldset_0_level">LEVEL, bits \[3:0\]</span>  
Threshold level field. The field can support 16 monotonic levels from `'0000'` to `'1111'`.

The value `'0000'` defines the Minimal invasion level. This setting has a greater risk of a trace unit buffer overflow.

The value `'1111'` defines the Maximum invasion level. This setting has a reduced risk of a trace unit buffer overflow.

> #### Note
>
> For some implementations, invasion might occur at the minimal invasion level.

One or more of the least significant bits of LEVEL are permitted to be <span class="small">RES0</span>. Arm recommends that LEVEL\[3:2\] are fully implemented. Arm strongly recommends that LEVEL\[3\] is always implemented. If one or more bits are <span class="small">RES0</span> and are written with a nonzero value, the effective value of LEVEL is rounded down to the nearest power of 2 value which has the <span class="small">RES0</span> bits as zero. For example, if LEVEL\[1:0\] are <span class="small">RES0</span> and a value of `'1110'` is written to LEVEL, the effective value of LEVEL is `'1100'`.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCSTALLCTLR

Must be programmed if implemented.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCSTALLCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x02C`    | TRCSTALLCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
