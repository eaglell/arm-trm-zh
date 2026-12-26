##### ​H9.5.5
CTIAUTHSTATUS, CTI Authentication Status register

##### H9.5.5 CTIAUTHSTATUS, CTI Authentication Status register

The CTIAUTHSTATUS characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for CTI.

<!-- -->

Configuration  
CTIAUTHSTATUS is in the Debug power domain.

This register is <span class="small">OPTIONAL</span>, and is required for CoreSight compliance.

<!-- -->

Attributes  
CTIAUTHSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_ctiauthstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acd8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acd8" />

</div>

<span id="field_ext_ctiauthstatus_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_CTIAUTHSTATUS_fieldset_0_Reserved">Bits \[27:24\]</span>  
Reserved, RAZ.

<!-- -->

Bits \[23:16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[15:12\]  
Reserved, RAZ.

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[7:4\]  
Reserved, RAZ.

<!-- -->

<span id="field_ext_ctiauthstatus_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
If EL3 is implemented, this field holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.NSNID.

If EL3 is not implemented and the implemented Security state is Secure state, this field holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.SNID.

<!-- -->

<span id="field_ext_ctiauthstatus_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
If EL3 is implemented, this field holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.NSID.

If EL3 is not implemented and the implemented Security state is Secure state, this field holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.SID.

###### Accessing CTIAUTHSTATUS

CTIAUTHSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| CTI           | `0xFB8`    | CTIAUTHSTATUS |

Accesses to this register are RO.
