##### ​H9.3.63
TRCRSR, Trace Resources Status Register

##### H9.3.63 TRCRSR, Trace Resources Status Register

The TRCRSR characteristics are:

Purpose  
Use this to set, or read, the status of the resources.

<!-- -->

Configuration  
External register TRCRSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCRSR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCRSR is a 32-bit register.

###### Field descriptions

<div id="ext_trcrsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ace3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ace3" />

</div>

<span id="field_ext_trcrsr_fieldset_0_reserved">Bits \[31:13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcrsr_fieldset_0_ta">TA, bit \[12\]</span>  
Tracing active.

| **TA** | **Meaning**            |
|--------|------------------------|
| `'0'`  | Tracing is not active. |
| `'1'`  | Tracing is active.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trcrsr_fieldset_0_eventm">EVENT\[\<m\>\], bit \[m+8\], for m = 3 to 0</span>  
Untraced status of ETEEvents.

| **EVENT\[\<m\>\]** | **Meaning**                                                                  |
|--------------------|------------------------------------------------------------------------------|
| `'0'`              | An ETEEvent \<m\> has not occurred.                                          |
| `'1'`              | An ETEEvent \<m\> has occurred while the resources were in the Paused state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When TRCIDR4.NUMRSPAIR == `'0000'`, access to this field is <span class="small">RES0</span>.
- Access to this field is <span class="small">RES0</span> if all of the following are true:
  - TRCIDR4.NUMRSPAIR != `'0000'`.
  - m \> UInt(TRCIDR0.NUMEVENT).
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_ext_TRCRSR_fieldset_0_Reserved">Bits \[7:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcrsr_fieldset_0_extinm">EXTIN\[\<m\>\], bit \[m\], for m = 3 to 0</span>  
The sticky status of the External Input Selectors.

| **EXTIN\[\<m\>\]** | **Meaning**                                                                                                             |
|--------------------|-------------------------------------------------------------------------------------------------------------------------|
| `'0'`              | An event selected by External Input Selector \<m\> has not occurred.                                                    |
| `'1'`              | At least one event selected by External Input Selector \<m\> has occurred while the resources were in the Paused state. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR5.NUMEXTINSEL), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCRSR

Must always be programmed.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Reads from this register might return an <span class="small">UNKNOWN</span> value if the trace unit is not in either of the Idle or Stable states.

TRCRSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x028`    | TRCRSR       |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
