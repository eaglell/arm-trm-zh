##### ​H9.5.37
CTIPIDR7, CTI Peripheral Identification Register 7

##### H9.5.37 CTIPIDR7, CTI Peripheral Identification Register 7

The CTIPIDR7 characteristics are:

Purpose  
Provides information to identify a CTI component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah">‘About the Peripheral identification scheme’</a>.

<!-- -->

Configuration  
CTIPIDR7 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR7 are <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIPIDR7 is a 32-bit register.

###### Field descriptions

<div id="ext_ctipidr7_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89940?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89940" />

</div>

<span id="field_ext_ctipidr7_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing CTIPIDR7

CTIPIDR7 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFDC`    | CTIPIDR7     |

Accesses to this register are RO.
