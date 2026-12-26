##### ​I5.5.5
AMCIDR2, Activity Monitors Component Identification Register
2

##### I5.5.5 AMCIDR2, Activity Monitors Component Identification Register 2

The AMCIDR2 characteristics are:

Purpose  
Provides information to identify an activity monitors component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">About the Component identification scheme</a>.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMCIDR2 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCIDR2 are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMCIDR2 is a 32-bit register.

###### Field descriptions

<div id="amu_amcidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c57?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c57" />

</div>

<span id="field_amu_amcidr2_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_amu_amcidr2_fieldset_0_prmbl_2">PRMBL_2, bits \[7:0\]</span>  
<span id="field_amu_amcidr2_fieldset_0_prmbl_2_prmbl_2">When FEAT_AMU_PIDR is implemented:</span>  
Preamble.

Reads as `0x05`.

Access to this field is RO.

<span id="field_amu_amcidr2_fieldset_0_prmbl_2_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing AMCIDR2

Accesses to this register use the following encodings:

Accessible at offset `0xFF8` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
