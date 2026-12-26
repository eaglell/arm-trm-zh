##### ​H9.3.27
TRCEVENTCTL1R, Trace Event Control 1 Register

##### H9.3.27 TRCEVENTCTL1R, Trace Event Control 1 Register

The TRCEVENTCTL1R characteristics are:

Purpose  
Controls the behavior of the ETEEvents that <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a> selects.

<!-- -->

Configuration  
External register TRCEVENTCTL1R bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-29-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_aarch64_trceventctl1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-29-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_aarch64_trceventctl1r">TRCEVENTCTL1R[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCEVENTCTL1R are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCEVENTCTL1R is a 32-bit register.

###### Field descriptions

<div id="ext_trceventctl1r_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3b6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3b6" />

</div>

<span id="field_ext_trceventctl1r_fieldset_0_reserved">Bits \[31:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trceventctl1r_fieldset_0_oe">OE, bit \[13\]</span>  
<span id="field_ext_trceventctl1r_fieldset_0_oe_oe">When TRCIDR5.OE == `'1'`:</span>  
ETE Trace Output Enable control.

| **OE** | **Meaning**                                                                                               |
|--------|-----------------------------------------------------------------------------------------------------------|
| `'0'`  | Trace output to any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is disabled. |
| `'1'`  | Trace output to any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0'`.

<span id="field_ext_trceventctl1r_fieldset_0_oe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trceventctl1r_fieldset_0_lpoverride">LPOVERRIDE, bit \[12\]</span>  
<span id="field_ext_trceventctl1r_fieldset_0_lpoverride_lpoverride">When TRCIDR5.LPOVERRIDE == `'1'`:</span>  
Low-power Override Mode select.

| **LPOVERRIDE** | **Meaning**                                                                                                                                      |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`          | Trace unit Low-power Override Mode is not enabled. That is, the trace unit is permitted to enter low-power state.                                |
| `'1'`          | Trace unit Low-power Override Mode is enabled. That is, entry to a low-power state does not affect the trace unit resources or trace generation. |

<span id="field_ext_trceventctl1r_fieldset_0_lpoverride_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trceventctl1r_fieldset_0_atb">ATB, bit \[11\]</span>  
<span id="field_ext_trceventctl1r_fieldset_0_atb_atb">When TRCIDR5.ATBTRIG == `'1'`:</span>  
AMBA Trace Bus (ATB) trigger enable.

If a CoreSight ATB interface is implemented then when ETEEvent 0 occurs the trace unit sets:

- ATID == `0x7D`.
- ATDATA to the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr">TRCTRACEIDR</a>.

If the width of ATDATA is greater than the width of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr">TRCTRACEIDR</a>.TRACEID then the trace unit zeroes the upper ATDATA bits.

If ETEEvent 0 is programmed to occur based on program execution, such as an Address Comparator, the ATB trigger might not be inserted into the ATB stream at the same time as any trace generated by that program execution is output by the trace unit. Typically, the generated trace might be buffered in a trace unit which means that the ATB trigger would be output before the associated trace is output.

If ETEEvent 0 is asserted multiple times in close succession, the trace unit is required to generate an ATB trigger for the first assertion, but might ignore one or more of the subsequent assertions. Arm recommends that the window in which ETEEvent 0 is ignored is limited only by the time taken to output an ATB trigger.

| **ATB** | **Meaning**              |
|---------|--------------------------|
| `'0'`   | ATB trigger is disabled. |
| `'1'`   | ATB trigger is enabled.  |

<span id="field_ext_trceventctl1r_fieldset_0_atb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRCEVENTCTL1R_fieldset_0_Reserved">Bits \[10:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trceventctl1r_fieldset_0_instenm">INSTEN\[\<m\>\], bit \[m\], for m = 3 to 0</span>  
Event element control.

| **INSTEN\[\<m\>\]** | **Meaning**                                                                 |
|---------------------|-----------------------------------------------------------------------------|
| `'0'`               | The trace unit does not generate an Event element \<m\>.                    |
| `'1'`               | The trace unit generates an Event element \<m\> when ETEEvent \<m\> occurs. |

Accessing this field has the following behavior:

- When TRCIDR4.NUMRSPAIR == `'0000'`, access to this field is <span class="small">RES0</span>.
- Access to this field is <span class="small">RES0</span> if all of the following are true:
  - TRCIDR4.NUMRSPAIR != `'0000'`.
  - m \> UInt(TRCIDR0.NUMEVENT).
- Otherwise, access to this field is RW.

###### Accessing TRCEVENTCTL1R

Must be programmed.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCEVENTCTL1R can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| ETE           | `0x024`    | TRCEVENTCTL1R |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
