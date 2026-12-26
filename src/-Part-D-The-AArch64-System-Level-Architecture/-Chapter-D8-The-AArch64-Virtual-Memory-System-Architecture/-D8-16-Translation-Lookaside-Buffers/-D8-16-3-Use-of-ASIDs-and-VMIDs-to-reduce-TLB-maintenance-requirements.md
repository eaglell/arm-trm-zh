##### ​D8.16.3 Use of ASIDs and VMIDs to reduce
TLB maintenance requirements

##### D8.16.3 Use of ASIDs and VMIDs to reduce TLB maintenance requirements

<div class="documents-inline-definition-list">

I <sub>LHWHR</sub>  
<div id="lhwhr">

TLB maintenance can be reduced during context switches by associating the translation table lookups from some translation regimes with an *address space identifier* (<span id="chdbhjggd8">ASID</span>), *virtual machine identifier* (<span id="chdhaiiai3">VMID</span>), or both.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DHRKH</sub>  
<div id="dhrkh">

The rules in this section apply only to translation regimes that support two privilege levels, and apply for each of the implemented Non-secure, Secure, and Realm Security states.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WPFJJ</sub>  
<div id="wpfjj">

The rules in this section use the following definitions of *controlling ELx*:

- EL1 is the controlling ELx of stage 1 translations in the EL1&0 translation regime.

- EL2 is the controlling ELx of stage 1 translations in the EL2&0 translation regime.

</div>

</div>

###### D8.16.3.1 Global and process-specific translation table entries

<div class="documents-inline-definition-list">

I <sub>FRDGD</sub>  
<div id="frdgd">

For translation regimes that use an ASID, it is possible to mark translations as global or non-global.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXNPZ</sub>  
<div id="xxnpz">

A TLB entry associated with a specific ASID value, or a specific ASID and a VMID value, can only be used to translate a VA in a context that is associated with the same ASID value, or ASID and VMID value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WTVTJ</sub>  
<div id="wtvtj">

For stage 1 of a translation regime that supports two privilege levels, non-global TLB entries are associated with a specific ASID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LCNWN</sub>  
<div id="lcnwn">

For stage 1 of a translation regime that can support two privilege levels, Arm expects that software configures translations specific to a process to be associated with a specific ASID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SHVGC</sub>  
<div id="shvgc">

For all of the following, the translation does not support association of a translation with an ASID, and all translations are treated as global:

- A stage 1 translation that supports a single privilege level

- The stage 2 component of a two stage translation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HGKKC</sub>  
<div id="hgkkc">

The ASID permits software to switch between process-specific translation table mappings without removing previous mappings cached for another ASID from a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LQMXG</sub>  
<div id="lqmxg">

For stage 1 of a translation regime that can support two privilege levels, each <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> has an ASID field.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCBSR</sub>  
<div id="scbsr">

All the following values of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 determine the ASID value that is used by the translations of both the lower VA range and upper VA range:

- If the value is 0, then the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a>.ASID is used.

- If the value is 1, then the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a>.ASID is used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PYWKY</sub>  
<div id="pywky">

For stage 1 of a translation regime that supports two privilege levels, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.A2 determines all of the following:

- If the value is 0, then the one ASID selected by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is used.

- If the value is 1, then two ASIDs are used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XPSGZ</sub>  
<div id="xpsgz">

For a controlling ELx, if two concurrent ASIDs are used, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 does not select which ASID field is used for the purpose of caching translations in a TLB, and instead all of the following apply:

- Any non-global translation of an address in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> VA range is associated with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a>.ASID.

- Any non-global translation of an address in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> VA range is associated with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a>.ASID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWLMM</sub>  
<div id="nwlmm">

The scope of `TLBI` operations is not affected by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.A2.

This means that a `TLBI ASIDE1*` operation removes TLB entries associated with the specified ASID, regardless of which half of the VA range those entries would be used to translate, and would not be required to remove any other TLB entries.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WBQGD</sub>  
<div id="wbqgd">

For execution at EL0, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a> is implemented, and either the EL1&0 or EL2&0 translation regime is used, the architecture defines a hardware-defined context as including an ASID. However, for execution at EL1 or at EL2 when using these translation regimes, the hardware-defined context does not include an ASID.

For more information see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-4-Restrictions-on-the-effects-of-speculation-from-Armv8-5?lang=en#chdhdfje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-4-Restrictions-on-the-effects-of-speculation-from-Armv8-5?lang=en#chdhdfje">Restrictions on the effects of speculation</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCLCL</sub>  
<div id="sclcl">

For a controlling ELx, if two concurrent ASIDs are used, then for the purposes of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a>, the ASID used in the hardware-defined context when executing at EL0 is one of the following:

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is 0, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a>.ASID.

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is 1, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a>.ASID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TYFYJ</sub>  
<div id="tyfyj">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres">FEAT_SPECRES</a> includes the notion of a target execution context, CTX, which includes the ASID if execution is at EL0. For more information see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-7-Execution--data-prediction-and-prefetching-restriction-System-instructions?lang=en#chdfeifg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-7-Execution--data-prediction-and-prefetching-restriction-System-instructions?lang=en#chdfeifg">Execution, data prediction and prefetching restriction System instructions</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FYTWV</sub>  
<div id="fytwv">

For a controlling ELx, if two concurrent ASIDs are used, then for the purposes of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres">FEAT_SPECRES</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2">FEAT_SPECRES2</a>, the ASID used in the target execution context for EL0 is one of the following:

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is 0, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a>.ASID.

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is 1, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a>.ASID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QGKGF</sub>  
<div id="qgkgf">

The nG bit in a Block descriptor and Page descriptor indicates one of the following:

- If the value is 0, the translation is global and the TLB entry applies to all ASID values.

- If the value is 1, the translation is non-global and the TLB entry applies to only the current ASID value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CHVGJ</sub>  
<div id="chvgj">

For a translation regime that supports global and non-global translations, translation table entries from lookup levels other than the final lookup level are treated as non-global, regardless of the value of the nG bit in the final lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYHZR</sub>  
<div id="jyhzr">

For a translation in Secure state, if the NSTable bit in a Table descriptor is 1 at any level of the translation table walk, then the resulting translation is treated as non-global, regardless of the nG bit value in the Block descriptor or Page descriptor for the translation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KDVGW</sub>  
<div id="kdvgw">

If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.FNGy is 1, where y is {0, 1}, then all of the following apply:

- For translations in the TTBRy_ELx VA range, the Block and Page descriptor nG field is <span class="small">IGNORED</span>.

- Address translations in the TTBRy_ELx VA range are cached in a TLB as non-global entries, regardless of the value of the Block or Page descriptor nG field.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QVBDY</sub>  
<div id="qvbdy">

The effects of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.FNGy apply regardless of the value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.A2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNPQX</sub>  
<div id="qnpqx">

If EL2 is enabled, then for the EL1&0 translation regime, TLB entries created for the regime are associated with the current VMID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YWBQX</sub>  
<div id="ywbqx">

If EL2 is enabled, then for the EL1&0 translation regime, TLB entries are associated with the current VMID in all cases, and include all of the following:

- For both global and non-global translations of any ASID value, and regardless of whether stage 2 translation is disabled, TLB entries containing information from stage 1 translation.

- For both stage 1 translation table walks and stage 1 OA, and regardless of whether stage 1 translation is disabled, TLB entries containing information from stage 2 translations.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CNTNV</sub>  
<div id="cntnv">

For the EL1&0 translation regime, if EL2 is enabled, then TLB entries are associated with a VMID regardless of whether stage 2 translation is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SLWFB</sub>  
<div id="slwfb">

If EL2 is enabled, then for the EL1&0 translation regime, TLB entries associated with a VMID are associated with a specific virtual machine.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HQXLL</sub>  
<div id="hqxll">

The VMID permits software to switch between virtual machines that have different VMIDs without removing previous translation table mappings from a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RWYWK</sub>  
<div id="rwywk">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID holds the current VMID.

</div>

</div>

###### D8.16.3.2 ASID size

<div class="documents-inline-definition-list">

R <sub>KHXQX</sub>  
<div id="khxqx">

The ASID size is an <span class="small">IMPLEMENTATION DEFINED</span> choice of 8 bits or 16 bits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NHTBK</sub>  
<div id="nhtbk">

The maximum supported ASID size is indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.ASIDBits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BZXYN</sub>  
<div id="bzxyn">

For an implementation that supports 16-bit ASIDs, all of the following values of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.AS specify whether <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx">TTBRn_ELx</a>.ASID\[15:8\] are used:

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.AS is 0, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx">TTBRn_ELx</a>.ASID\[15:8\] are not used and are treated in all of the following ways:

  - For every purpose other than direct reads of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a>.ASID and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a>.ASID, the bits are ignored by hardware.

  - When used for allocating and matching entries in a TLB, the bits are treated as if they are all zeros.

- If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.AS is 1, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbrn_elx">TTBRn_ELx</a>.ASID\[15:8\] are used for allocating and matching entries in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZRWYC</sub>  
<div id="zrwyc">

Bits\[15:8\] of the ASID field in `TLBI{P}` instructions are considered by hardware regardless of the value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.AS.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKTBP</sub>  
<div id="nktbp">

For a translation using VMSAv8-32, if the implementation supports 16-bit ASIDs, then the 8-bit ASID used is zero-extended to 16 bits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DJKMH</sub>  
<div id="djkmh">

The AArch32 ASID size is 8 bits.

</div>

</div>

###### D8.16.3.3 VMID size

<div class="documents-inline-definition-list">

R <sub>RPSHN</sub>  
<div id="rpshn">

The VMID size is an <span class="small">IMPLEMENTATION DEFINED</span> choice of 8 bits or 16 bits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VLKQX</sub>  
<div id="vlkqx">

The maximum supported VMID size is specified by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.VMIDBits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZDPJB</sub>  
<div id="zdpjb">

If and only if EL2 is using AArch64, then use of a 16-bit VMID is permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MDGYK</sub>  
<div id="mdgyk">

For an implementation that supports a 16-bit VMID, all of the following values of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS specify whether <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID\[15:8\] are used:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID\[15:8\] are not used and are treated in all of the following ways:

  - For every purpose other than direct reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID, the bits are ignored by hardware.

  - When used for allocating and matching entries in a TLB, the bits are treated as if they are all zeros.

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 1, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID\[15:8\] are used.

</div>

</div>

###### D8.16.3.4 Common not private translations

<div class="documents-inline-definition-list">

I <sub>XJYLH</sub>  
<div id="xjylh">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ttcnp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ttcnp">FEAT_TTCNP</a> allows multiple PEs in the same Inner Shareable domain and operating in the same translation regime to use the same translation table entries in a given translation stage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FWQJZ</sub>  
<div id="fwqjz">

If all of the following conditions are met, translation table entries pointed to by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> are shared with all other PEs in the Inner Shareable domain, and are referred to as common not private translation tables:

- For the PEs that share the translation tables, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>.CnP is 1.

- For the PEs that share the translation tables, the same translation regime in the same Security state applies to the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>.

- If an ASID applies to the corresponding translation stage, then all of the PEs that share non-global translation table entries are required to have the same current ASID.

- If a VMID applies to the corresponding translation stage, then all of the PEs that share translation table entries are required to have the same current VMID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGDJT</sub>  
<div id="lgdjt">

For a common not private translation table, if a System register field with all of the following characteristics is set by a particular PE to a value that is different than the value set by the other PEs, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the System register field is interpreted using the value of the particular PE or the value of one of the other PEs that are sharing the translation table entry:

- The register field applies to the translation stage.

- The register field is permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZVRZW</sub>  
<div id="zvrzw">

For a translation regime with both stage 1 and stage 2 translations, a TLB entry can be shared between different PEs in one or more of the following cases only if the value of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>.CnP bit is 1 for both stages of translation:

- The TLB entry holds information from stage 1 translation only.

- The TLB entry combines information from stage 1 and stage 2 translations.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YVLVD</sub>  
<div id="yvlvd">

The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>.CnP bit is permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QLGWZ</sub>  
<div id="qlgwz">

For a common not private translation table, if a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> does not point to the same translation table as the other <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> registers, then the system is misconfigured and an address translation using that <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> causes one of the following to occur:

- Multiple hits in a TLB, which is permitted to generate a TLB conflict abort.

- A <span class="small">CONSTRAINED UNPREDICTABLE</span> result due to caching of control or data values.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-1-MMU-fault-types?lang=en#mdsec_tlb_conflict_abort" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-1-MMU-fault-types?lang=en#mdsec_tlb_conflict_abort">TLB conflict abort</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh"><span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values</a>.

</div>

</div>
