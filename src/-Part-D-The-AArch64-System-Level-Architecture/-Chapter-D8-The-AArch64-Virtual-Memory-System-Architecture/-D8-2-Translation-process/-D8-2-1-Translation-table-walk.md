##### ​D8.2.1
Translation table walk

##### D8.2.1 Translation table walk

<div class="documents-inline-definition-list">

R <sub>BTTHB</sub>  
<div id="btthb">

A translation table walk is the set of translation table lookups that are required to do all of the following:

- For a single stage translation at stage 1, translate a VA to a PA.

- For two translation stages and stage 1 is disabled, translate an IPA to a PA.

- For a two stage translation, all of the following:

  - For a stage 1 translation, translate a VA to an IPA.

  - For a stage 2 translation, translate an IPA to a PA for each of the stage 1 translation table lookups.

  - For a stage 2 translation, translate an IPA to a PA for the stage 1 OA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RHQPX</sub>  
<div id="rhqpx">

When a translation table walk begins, the initial translation table lookup uses the translation table base address stored in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> register to locate the translation table.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YKQTS</sub>  
<div id="ykqts">

When a translation table lookup occurs, the descriptor held in the translation table entry is read as one of the following:

- For the VMSAv8-64 translation system, an 8-byte single-copy atomic access.

- For the VMSAv9-128 translation system, a 16-byte single-copy atomic access.

For information on the translation table alignment requirements, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-5-Translation-table-and-translation-table-lookup-properties?lang=en#mdsec_translation_table_alignment" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-5-Translation-table-and-translation-table-lookup-properties?lang=en#mdsec_translation_table_alignment">Translation table alignment</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YPWQG</sub>  
<div id="ypwqg">

The descriptor type indicates one of the following:

- The translation table walk is complete and the translation table entry is the final entry.

- The translation table walk requires an extra lookup at the next higher lookup level.

- The descriptor is invalid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NMTJN</sub>  
<div id="nmtjn">

All of the following descriptor types conclude the translation process:

- Page descriptor.

- Block descriptor.

- Invalid descriptor.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#mdsec_translation_table_descriptor_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#mdsec_translation_table_descriptor_formats">Translation table descriptor formats</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WMLYG</sub>  
<div id="wmlyg">

When an Invalid descriptor is returned during the translation process, a Translation fault at the current lookup level is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QPHCD</sub>  
<div id="qphcd">

When an extra lookup level is required, the descriptor contains all of the following information:

- The translation table base address of the next lookup level.

- For stage 1 descriptors, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HPD*n* is 0, then the descriptor has hierarchical access permissions that are applied to the final translation.

- If the translation is made in a Secure translation regime, then a stage 1 descriptor indicates whether the base address is in the Secure address space or the Non-secure address space, unless a hierarchical control at a previous lookup level has indicated that it is required to be in the Non-secure address space.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_security_state_of_translation_table_lookups" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_security_state_of_translation_table_lookups">Security state of translation table lookups</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VSJGV</sub>  
<div id="vsjgv">

For a translation lookup level, the translation table base address is one of the following:

- For the initial lookup level, the aligned value of the appropriate <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>.BADDR field.

- For subsequent lookup levels, the next-level translation table base address returned by the previous lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HFBGP</sub>  
<div id="hfbgp">

For the VMSAv9-128 translation system, the Skip level (SKL) field in the descriptors and translation table base address registers permit the translation table walk to skip subsequent lookup levels.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZMMXH</sub>  
<div id="zmmxh">

When the last lookup level of a translation stage returns a valid descriptor, it contains all of the following:

- The OA from the translation stage.

- The memory region access permissions.

- The memory region attributes.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes?lang=en#mdsec_memory_region_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes?lang=en#mdsec_memory_region_attributes">Memory region attributes</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control?lang=en#mdsec_memory_access_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control?lang=en#mdsec_memory_access_control">Memory access control</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RZHGL</sub>  
<div id="rzhgl">

For a translation regime that uses two translation stages, the stage 1 descriptor addresses require stage 2 translation from IPA to PA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NLLYJ</sub>  
<div id="nllyj">

When a translation table walk succeeds, all of the following are returned:

- The OA.

- If the translation table walk is made in a Secure translation regime, then the information returned indicates whether the OA is in the Secure IPA or PA space, or the Non-secure IPA or PA space.

- If the translation table walk is made in a Realm translation regime, then the information returned indicates whether the OA is in the Realm PA space, or the Non-secure PA space.

- If the translation table walk is made in Root state, then the OA can be in the Root, Realm, Secure, or Non-secure PA spaces.

- The output memory region attributes.

- The output memory region access permissions.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_security_state_of_translation_table_lookups" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_security_state_of_translation_table_lookups">Security state of translation table lookups</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VPFHD</sub>  
<div id="vpfhd">

The following figure is a generalized view of a single address translation stage with three lookup levels.

<div id="fig_mdfig_genviewaddrtrans" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-1 Generalized view of a single address translation stage</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1da?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1da" alt="Generalized view of a single address translation stage" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JWQFM</sub>  
<div id="jwqfm">

If all of the following are true, then a translation table entry is permitted to be cached in a Translation Lookaside Buffer (TLB):

- The entry is valid.

- Using the entry does not generate a Translation fault, an Address size fault, or an Access flag fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZTRGT</sub>  
<div id="ztrgt">

TLB caching can reduce the number of required translation table lookups.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JQDTN</sub>  
<div id="jqdtn">

If two address translation stages are used and when a full translation table walk at both stages is required, then all of the following apply:

- S1 is the number of lookup levels required for a stage 1 translation.

- S2 is the number of lookup levels required for a stage 2 translation.

- The maximum number of translation table lookups required is (S1+1)\*(S2+1)-1.

</div>

</div>
