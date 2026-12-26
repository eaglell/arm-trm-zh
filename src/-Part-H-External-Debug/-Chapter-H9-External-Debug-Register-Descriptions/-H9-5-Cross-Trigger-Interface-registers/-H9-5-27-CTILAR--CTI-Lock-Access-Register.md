##### ​H9.5.27
CTILAR, CTI Lock Access Register

##### H9.5.27 CTILAR, CTI Lock Access Register

The CTILAR characteristics are:

Purpose  
Allows or disallows access to the CTI registers through a memory-mapped interface.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Cross-Trigger Interface registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Cross-Trigger Interface registers. It does not, and cannot, prevent all accidental or malicious damage.

<!-- -->

Configuration  
CTILAR is in the Debug power domain.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a> is implemented, the Software Lock is not implemented.

Software uses CTILAR to set or clear the lock, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-28-CTILSR--CTI-Lock-Status-Register?lang=en#reg_ext_ctilsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-28-CTILSR--CTI-Lock-Status-Register?lang=en#reg_ext_ctilsr">CTILSR</a> to check the current status of the lock.

<!-- -->

Attributes  
CTILAR is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_ctilar_fieldset_0">When CTI Software Lock is implemented:</span>  
<div id="ext_ctilar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed898f7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed898f7" />

</div>

<span id="field_ext_ctilar_fieldset_0_key">KEY, bits \[31:0\]</span>  
Lock Access control. Writing the key value `0xC5ACCE55` to this field unlocks the lock, enabling write accesses to this component’s registers through a memory-mapped interface.

Writing any other value to this register locks the lock, disabling write accesses to this component’s registers through a memory mapped interface.

<!-- -->

<span id="fieldset_ext_ctilar_fieldset_1">Otherwise:</span>  
<div id="ext_ctilar_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b52?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b52" />

</div>

Otherwise

<span id="field_ext_ctilar_fieldset_1_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing CTILAR

CTILAR can be accessed through the memory-mapped interfaces:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFB0`    | CTILAR       |

Accesses to this register are WO.
