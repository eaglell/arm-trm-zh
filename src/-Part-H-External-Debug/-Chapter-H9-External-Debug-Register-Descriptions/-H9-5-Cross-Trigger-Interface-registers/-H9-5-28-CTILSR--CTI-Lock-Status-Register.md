##### ​H9.5.28
CTILSR, CTI Lock Status Register

##### H9.5.28 CTILSR, CTI Lock Status Register

The CTILSR characteristics are:

Purpose  
Indicates the current status of the Software Lock for CTI registers.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Cross-Trigger Interface registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Cross-Trigger Interface registers. It does not, and cannot, prevent all accidental or malicious damage.

<!-- -->

Configuration  
CTILSR is in the Debug power domain.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a> is implemented, the Software Lock is not implemented.

Software uses <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-27-CTILAR--CTI-Lock-Access-Register?lang=en#reg_ext_ctilar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-27-CTILAR--CTI-Lock-Access-Register?lang=en#reg_ext_ctilar">CTILAR</a> to set or clear the lock, and CTILSR to check the current status of the lock.

<!-- -->

Attributes  
CTILSR is a 32-bit register.

###### Field descriptions

<div id="ext_ctilsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b333?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b333" />

</div>

<span id="field_ext_ctilsr_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctilsr_fieldset_0_ntt">nTT, bit \[2\]</span>  
Not thirty-two bit access required. RAZ.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="fieldset_ext_ctilsr_fieldset_0_slk">SLK, bit \[1\]</span>  
<span id="field_ext_ctilsr_fieldset_0_slk_slk">When CTI Software Lock is implemented:</span>  
Software Lock status for this component. For an access to LSR that is not a memory-mapped access, or when the Software Lock is not implemented, this field is <span class="small">RES0</span>.

For memory-mapped accesses when the Software Lock is implemented, possible values of this field are:

| **SLK** | **Meaning**                                                                                 |
|---------|---------------------------------------------------------------------------------------------|
| `'0'`   | Lock clear. Writes are permitted to this component’s registers.                             |
| `'1'`   | Lock set. Writes to this component’s registers are ignored, and reads have no side effects. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'1'`.

<span id="field_ext_ctilsr_fieldset_0_slk_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="field_ext_ctilsr_fieldset_0_sli">SLI, bit \[0\]</span>  
Software Lock implemented. For an access to LSR that is not a memory-mapped access, this field is RAZ.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SLI** | **Meaning**                                                |
|---------|------------------------------------------------------------|
| `'0'`   | Software Lock not implemented or not memory-mapped access. |
| `'1'`   | Software Lock implemented and memory-mapped access.        |

Access to this field is RO.

###### Accessing CTILSR

CTILSR can be accessed through the memory-mapped interfaces:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFB4`    | CTILSR       |

Accesses to this register are RO.
