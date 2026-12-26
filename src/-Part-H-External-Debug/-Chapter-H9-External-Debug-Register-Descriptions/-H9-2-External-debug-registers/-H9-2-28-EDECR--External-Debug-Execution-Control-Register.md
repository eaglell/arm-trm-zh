##### ​H9.2.28 EDECR,
External Debug Execution Control Register

##### H9.2.28 EDECR, External Debug Execution Control Register

The EDECR characteristics are:

Purpose  
Controls Halting debug events.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDECR is in the Core power domain. Otherwise, EDECR is in the Debug power domain.

<!-- -->

Attributes  
EDECR is a 32-bit register.

###### Field descriptions

<div id="ext_edecr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae62?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae62" />

</div>

<span id="field_ext_edecr_fieldset_0_reserved">Bits \[31:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edecr_fieldset_0_trbe">TRBE, bit \[6\]</span>  
<span id="field_ext_edecr_fieldset_0_trbe_trbe">When FEAT_Debugv8p9 is implemented and FEAT_TRBE_EXT is implemented:</span>  
Trace Buffer External Debug Request Enable.

| **TRBE** | **Meaning**                                   |
|----------|-----------------------------------------------|
| `'0'`    | Trace Buffer External Debug Request disabled. |
| `'1'`    | Trace Buffer External Debug Request enabled.  |

This field is in the Core power domain.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edecr_fieldset_0_trbe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edecr_fieldset_0_trce">TRCE, bit \[5\]</span>  
<span id="field_ext_edecr_fieldset_0_trce_trce">When FEAT_ETEv1p3 is implemented and FEAT_Debugv8p9 is implemented:</span>  
ETE External Debug Request Enable.

| **TRCE** | **Meaning**                          |
|----------|--------------------------------------|
| `'0'`    | ETE External Debug Request disabled. |
| `'1'`    | ETE External Debug Request enabled.  |

This field is in the Core power domain.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edecr_fieldset_0_trce_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edecr_fieldset_0_pme">PME, bit \[4\]</span>  
<span id="field_ext_edecr_fieldset_0_pme_pme">When FEAT_Debugv8p9 is implemented and FEAT_PMUv3p9 is implemented:</span>  
PMU Overflow External Debug Request Enable.

| **PME** | **Meaning**                                   |
|---------|-----------------------------------------------|
| `'0'`   | PMU Overflow External Debug Request disabled. |
| `'1'`   | PMU Overflow External Debug Request enabled.  |

This field is in the Core power domain.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edecr_fieldset_0_pme_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_EDECR_fieldset_0_Reserved">Bit \[3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edecr_fieldset_0_ss">SS, bit \[2\]</span>  
Halting step enable. Possible values of this field are:

| **SS** | **Meaning**                        |
|--------|------------------------------------|
| `'0'`  | Halting step debug event disabled. |
| `'1'`  | Halting step debug event enabled.  |

If the value of EDECR.SS is changed when the PE is in Non-debug state, behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#beiccchj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#beiccchj">‘Changing the value of EDECR.SS when not in Debug state’</a>.

The reset behavior of this field is:

- On a Cold reset, when FEAT_DoPD is implemented, this field resets to `'0'`.
- On an External debug reset, when FEAT_DoPD is not implemented, this field resets to `'0'`.

<!-- -->

<span id="fieldset_ext_edecr_fieldset_0_rce">RCE, bit \[1\]</span>  
<span id="field_ext_edecr_fieldset_0_rce_rce">When FEAT_DoPD is not implemented:</span>  
Reset Catch Enable.

| **RCE** | **Meaning**                       |
|---------|-----------------------------------|
| `'0'`   | Reset Catch debug event disabled. |
| `'1'`   | Reset Catch debug event enabled.  |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

<span id="field_ext_edecr_fieldset_0_rce_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edecr_fieldset_0_osuce">OSUCE, bit \[0\]</span>  
<span id="field_ext_edecr_fieldset_0_osuce_osuce">When FEAT_DoPD is not implemented:</span>  
OS Unlock Catch Enable.

| **OSUCE** | **Meaning**                           |
|-----------|---------------------------------------|
| `'0'`     | OS Unlock Catch debug event disabled. |
| `'1'`     | OS Unlock Catch debug event enabled.  |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

<span id="field_ext_edecr_fieldset_0_osuce_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing EDECR

EDECR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x024`    | EDECR        |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
