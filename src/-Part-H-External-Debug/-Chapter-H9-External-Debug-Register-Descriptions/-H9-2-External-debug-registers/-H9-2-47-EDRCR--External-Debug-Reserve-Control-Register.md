##### ​H9.2.47 EDRCR,
External Debug Reserve Control Register

##### H9.2.47 EDRCR, External Debug Reserve Control Register

The EDRCR characteristics are:

Purpose  
This register is used to allow imprecise entry to Debug state and clear sticky bits in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.

<!-- -->

Configuration  
EDRCR is in the Core power domain.

<!-- -->

Attributes  
EDRCR is a 32-bit register.

###### Field descriptions

<div id="ext_edrcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adce?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adce" />

</div>

<span id="field_ext_edrcr_fieldset_0_reserved">Bits \[31:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edrcr_fieldset_0_cbrrq">CBRRQ, bit \[4\]</span>  
Allow imprecise entry to Debug state. The actions on writing to this bit are:

| **CBRRQ** | **Meaning**                                                                          |
|-----------|--------------------------------------------------------------------------------------|
| `'0'`     | No action.                                                                           |
| `'1'`     | Allow imprecise entry to Debug state, for example by canceling pending bus accesses. |

Setting this bit to 1 allows a debugger to request imprecise entry to Debug state. An External Debug Request debug event must be pending before the debugger sets this bit to 1.

This feature is optional. If this feature is not implemented, writes to this bit are ignored.

<!-- -->

<span id="field_ext_edrcr_fieldset_0_cspa">CSPA, bit \[3\]</span>  
Clear Sticky Pipeline Advance. This bit is used to clear the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.PipeAdv bit to 0. The actions on writing to this bit are:

| **CSPA** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | No action.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `'1'`    | Clear the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.PipeAdv bit to 0. |

<!-- -->

<span id="field_ext_edrcr_fieldset_0_cse">CSE, bit \[2\]</span>  
Clear Sticky Error. Used to clear the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a> cumulative error bits to 0. The actions on writing to this bit are:

| **CSE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | No action.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'1'`   | Clear the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.{TXU, RXO, ERR} bits, and, if the PE is in Debug state, the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.ITO bit, to 0. |

<!-- -->

<span id="field_ext_EDRCR_fieldset_0_Reserved">Bits \[1:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing EDRCR

EDRCR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x090`    | EDRCR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
