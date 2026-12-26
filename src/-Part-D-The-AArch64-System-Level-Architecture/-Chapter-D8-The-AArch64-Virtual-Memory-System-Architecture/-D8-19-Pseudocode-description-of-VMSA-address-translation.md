#### ​D8.19 Pseudocode description of VMSA
address translation

#### D8.19 Pseudocode description of VMSA address translation

<div class="documents-inline-definition-list">

I <sub>ZMHCV</sub>  
<div id="zmhcv">

The Arm architecture defines pseudocode that describes the translation table walk.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>STKYL</sub>  
<div id="stkyl">

**Full Physical Address**

A complete PA necessary to identify a location in physical memory is captured by the type `FullAddress`. This is composed of:

- A bitstring `address`, which identifies the PA.
- An enumeration `paspace` which identifies the PA space.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MXLCQ</sub>  
<div id="mxlcq">

**Address translation**

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-738-AArch64-TranslateAddress?lang=en#asl_func_aarch64_translateaddress_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-738-AArch64-TranslateAddress?lang=en#asl_func_aarch64_translateaddress_4"><code>AArch64_TranslateAddress</code></a>`()` acts as the entry point to VMSA and performs the required address translation based on the provided parameters and System register configurations. The function returns an <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-840-AddressDescriptor?lang=en#asl_type_addressdescriptor" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-840-AddressDescriptor?lang=en#asl_type_addressdescriptor"><code>AddressDescriptor</code></a> structure holding valid data for either of the following:

- Target memory address and attributes for a non-faulting translation.
- Fault details holding data to be populated in syndrome registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LTNYC</sub>  
<div id="ltnyc">

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-727-AArch64-FullTranslate?lang=en#asl_func_aarch64_fulltranslate_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-727-AArch64-FullTranslate?lang=en#asl_func_aarch64_fulltranslate_4"><code>AArch64_FullTranslate</code></a>`()` selects the translation regime and performs first and potentially second stage of translation returning the PA and attributes of target memory. <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-730-AArch64-S1Translate?lang=en#asl_func_aarch64_s1translate_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-730-AArch64-S1Translate?lang=en#asl_func_aarch64_s1translate_6"><code>AArch64_S1Translate</code></a>`()` carries out the first stage of translation when stage 1 is not disabled, mapping the VA to the IPA and carrying out permission checks. Otherwise, <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-729-AArch64-S1DisabledOutput?lang=en#asl_func_aarch64_s1disabledoutput_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-729-AArch64-S1DisabledOutput?lang=en#asl_func_aarch64_s1disabledoutput_5"><code>AArch64_S1DisabledOutput</code></a>`()` assigns the appropriate memory attributes and flat maps the input address to the output address. <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-732-AArch64-S2Translate?lang=en#asl_func_aarch64_s2translate_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-732-AArch64-S2Translate?lang=en#asl_func_aarch64_s2translate_5"><code>AArch64_S2Translate</code></a>`()` carries out stage 2 translation for the EL1&0 translation regime when enabled mapping the IPA to the PA. Otherwise, the IPA is the PA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KKVJD</sub>  
<div id="kkvjd">

**Translation table walk**

Each stage of translation has a separate walk function, <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-750-AArch64-S1Walk?lang=en#asl_func_aarch64_s1walk_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-750-AArch64-S1Walk?lang=en#asl_func_aarch64_s1walk_6"><code>AArch64_S1Walk</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-754-AArch64-S2Walk?lang=en#asl_func_aarch64_s2walk_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-754-AArch64-S2Walk?lang=en#asl_func_aarch64_s2walk_5"><code>AArch64_S2Walk</code></a>`()`, corresponding to the first and second stage of translation respectively. Each use walk parameters extracted from related System registers. Parameters are collected based on the active translation regime.

For instance, stage 1 EL2 translation regime parameters are obtained and returned by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-779-AArch64-S1TTWParamsEL2?lang=en#asl_func_aarch64_s1ttwparamsel2_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-779-AArch64-S1TTWParamsEL2?lang=en#asl_func_aarch64_s1ttwparamsel2_1"><code>AArch64_S1TTWParamsEL2</code></a>`()`. Given these parameters, a walk initializes a walk state of the type `TTWState`, holding the base address of the first translation table.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XWTPZ</sub>  
<div id="xwtpz">

The walk progressively fetches and decodes translation Table descriptors, updating the walk state to the next base address as it descends through the levels of tables until a Block or Page descriptor is discovered or an invalid descriptor is fetched. Decoding the descriptor for both stage 1 and stage 2 walks is carried out by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-742-AArch64-DecodeDescriptorType?lang=en#asl_func_aarch64_decodedescriptortype_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-742-AArch64-DecodeDescriptorType?lang=en#asl_func_aarch64_decodedescriptortype_6"><code>AArch64_DecodeDescriptorType</code></a>`()`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YMSFF</sub>  
<div id="ymsff">

For a non-faulting walk, three items are returned by a translation table walk:

- The final walk state.

- The final descriptor fetched.

- The address of the final descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KGLCH</sub>  
<div id="kglch">

The final descriptor and its address are used to update the descriptor as specified by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag">Hardware management of the Access flag</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">Hardware management of the dirty state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RQKNH</sub>  
<div id="rqknh">

A faulting walk could report one of the following at a specified level:

- Translation Fault.

- Address size Fault.

- Access flag Fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DNSWC</sub>  
<div id="dnswc">

**Hardware update of Translation Table descriptors**

The walk parameters collected from System registers indicate the ability to update the access flag or set write permissions within descriptors. This is controlled by the Dirty Bit Modifier, and the conditions specified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag">Hardware management of the Access flag</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">Hardware management of the dirty state</a>. The translation functions <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-730-AArch64-S1Translate?lang=en#asl_func_aarch64_s1translate_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-730-AArch64-S1Translate?lang=en#asl_func_aarch64_s1translate_6"><code>AArch64_S1Translate</code></a>`()` or <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-732-AArch64-S2Translate?lang=en#asl_func_aarch64_s2translate_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-732-AArch64-S2Translate?lang=en#asl_func_aarch64_s2translate_5"><code>AArch64_S2Translate</code></a>`()` set the appropriate descriptor bits returned by the walk functions and call <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-728-AArch64-MemSwapTableDesc?lang=en#asl_func_aarch64_memswaptabledesc_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-728-AArch64-MemSwapTableDesc?lang=en#asl_func_aarch64_memswaptabledesc_7"><code>AArch64_MemSwapTableDesc</code></a>`()` to swap the old descriptor for the updated one in an atomic fashion.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DKMRY</sub>  
<div id="dkmry">

**Address decoding and calculation**

The walk state is initialized to hold the base address of the first translation table. For stage 1, the base address is acquired using <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-687-AArch64-S1TTBaseAddress?lang=en#asl_func_aarch64_s1ttbaseaddress_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-687-AArch64-S1TTBaseAddress?lang=en#asl_func_aarch64_s1ttbaseaddress_4"><code>AArch64_S1TTBaseAddress</code></a>`()`, which decodes <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> registers depending on the regime and the range the VA corresponds to. For stage 2, the base address is acquired using <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-692-AArch64-S2TTBaseAddress?lang=en#asl_func_aarch64_s2ttbaseaddress_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-692-AArch64-S2TTBaseAddress?lang=en#asl_func_aarch64_s2ttbaseaddress_4"><code>AArch64_S2TTBaseAddress</code></a>`()`, which decodes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2">VSTTBR_EL2</a> registers depending on the Security state of the executing PE. The walk progressively fetches and decodes translation Table descriptors, updating the walk state to the next base address utilizing <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-682-AArch64-NextTableBase?lang=en#asl_func_aarch64_nexttablebase_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-682-AArch64-NextTableBase?lang=en#asl_func_aarch64_nexttablebase_6"><code>AArch64_NextTableBase</code></a>`()` as it descends through the levels of tables. Prior to every descriptor fetch, apart from the fetch at the start level, the base address is indexed by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-688-AArch64-S1TTEntryAddress?lang=en#asl_func_aarch64_s1ttentryaddress_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-688-AArch64-S1TTEntryAddress?lang=en#asl_func_aarch64_s1ttentryaddress_7"><code>AArch64_S1TTEntryAddress</code></a>`()` for stage 1 or <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-693-AArch64-S2TTEntryAddress?lang=en#asl_func_aarch64_s2ttentryaddress_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-693-AArch64-S2TTEntryAddress?lang=en#asl_func_aarch64_s2ttentryaddress_5"><code>AArch64_S2TTEntryAddress</code></a>`()` for stage 2 to point to the specific table entry. Indexing at the start level is shown in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-685-AArch64-S1SLTTEntryAddress?lang=en#asl_func_aarch64_s1slttentryaddress_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-685-AArch64-S1SLTTEntryAddress?lang=en#asl_func_aarch64_s1slttentryaddress_4"><code>AArch64_S1SLTTEntryAddress</code></a>`()` for stage 1 and in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-690-AArch64-S2SLTTEntryAddress?lang=en#asl_func_aarch64_s2slttentryaddress_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-690-AArch64-S2SLTTEntryAddress?lang=en#asl_func_aarch64_s2slttentryaddress_3"><code>AArch64_S2SLTTEntryAddress</code></a>`()` for stage 2. The final walk state would hold the base address for the output block or page; this is extracted from the Leaf descriptor in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-684-AArch64-S1LeafBase?lang=en#asl_func_aarch64_s1leafbase_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-684-AArch64-S1LeafBase?lang=en#asl_func_aarch64_s1leafbase_4"><code>AArch64_S1LeafBase</code></a>`()` for stage 1 and in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-689-AArch64-S2LeafBase?lang=en#asl_func_aarch64_s2leafbase_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-689-AArch64-S2LeafBase?lang=en#asl_func_aarch64_s2leafbase_4"><code>AArch64_S2LeafBase</code></a>`()` for stage 2.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GDTNP</sub>  
<div id="gdtnp">

**Memory attribute decoding**

If a stage of translation is enabled, fetched descriptors that are blocks or pages encode memory attributes assigned to the output of translation. Stage 1 memory attributes are decoded by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-793-S1DecodeMemAttrs?lang=en#asl_func_s1decodememattrs_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-793-S1DecodeMemAttrs?lang=en#asl_func_s1decodememattrs_3"><code>S1DecodeMemAttrs</code></a>`()`. Likewise, the stage 2 memory attributes are decoded by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-799-S2DecodeMemAttrs?lang=en#asl_func_s2decodememattrs_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-799-S2DecodeMemAttrs?lang=en#asl_func_s2decodememattrs_3"><code>S2DecodeMemAttrs</code></a>`()` followed by combining stage 1 and stage 2 attributes by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-796-S2CombineS1MemAttrs?lang=en#asl_func_s2combines1memattrs_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-796-S2CombineS1MemAttrs?lang=en#asl_func_s2combines1memattrs_3"><code>S2CombineS1MemAttrs</code></a>`()`. However, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> is enabled, this behavior is overridden and memory attributes are decoded as specified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled">Stage 2 memory type and Cacheability attributes when FWB is enabled</a>. This is captured by the function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-720-AArch64-S2ApplyFWBMemAttrs?lang=en#asl_func_aarch64_s2applyfwbmemattrs_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-720-AArch64-S2ApplyFWBMemAttrs?lang=en#asl_func_aarch64_s2applyfwbmemattrs_4"><code>AArch64_S2ApplyFWBMemAttrs</code></a>`()`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HGFRX</sub>  
<div id="hgfrx">

**Fault detection**

As soon as translation is invoked a reserve `FaultRecord` accompanies the process capturing the stage and level of translation as it proceeds. When a fault is detected, it is reflected in the `FaultRecord` and reported back as the result of translation with the most recent state to be reported already captured within. The following functions detect a certain type of fault:

- The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-699-AArch64-S1CheckPermissions?lang=en#asl_func_aarch64_s1checkpermissions_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-699-AArch64-S1CheckPermissions?lang=en#asl_func_aarch64_s1checkpermissions_7"><code>AArch64_S1CheckPermissions</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-708-AArch64-S2CheckPermissions?lang=en#asl_func_aarch64_s2checkpermissions_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-708-AArch64-S2CheckPermissions?lang=en#asl_func_aarch64_s2checkpermissions_5"><code>AArch64_S2CheckPermissions</code></a>`()` functions check permissions for stage 1 and stage 2 respectively.

- The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-703-AArch64-S1HasAlignmentFaultDueToMemType?lang=en#asl_func_aarch64_s1hasalignmentfaultduetomemtype_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-703-AArch64-S1HasAlignmentFaultDueToMemType?lang=en#asl_func_aarch64_s1hasalignmentfaultduetomemtype_5"><code>AArch64_S1HasAlignmentFaultDueToMemType</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-712-AArch64-S2HasAlignmentFaultDueToMemType?lang=en#asl_func_aarch64_s2hasalignmentfaultduetomemtype_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-712-AArch64-S2HasAlignmentFaultDueToMemType?lang=en#asl_func_aarch64_s2hasalignmentfaultduetomemtype_3"><code>AArch64_S2HasAlignmentFaultDueToMemType</code></a>`()` functions detect an alignment fault for stage 1 and stage 2 respectively.

- The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-707-AArch64-S1TxSZFaults?lang=en#asl_func_aarch64_s1txszfaults_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-707-AArch64-S1TxSZFaults?lang=en#asl_func_aarch64_s1txszfaults_2"><code>AArch64_S1TxSZFaults</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-718-AArch64-S2TxSZFaults?lang=en#asl_func_aarch64_s2txszfaults_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-718-AArch64-S2TxSZFaults?lang=en#asl_func_aarch64_s2txszfaults_2"><code>AArch64_S2TxSZFaults</code></a>`()` functions detect a Translation fault caused by erroneous configuration of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T*n*SZ field. Also, the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-713-AArch64-S2InconsistentSL?lang=en#asl_func_aarch64_s2inconsistentsl_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-713-AArch64-S2InconsistentSL?lang=en#asl_func_aarch64_s2inconsistentsl_1"><code>AArch64_S2InconsistentSL</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-715-AArch64-S2InvalidSL?lang=en#asl_func_aarch64_s2invalidsl_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-715-AArch64-S2InvalidSL?lang=en#asl_func_aarch64_s2invalidsl_1"><code>AArch64_S2InvalidSL</code></a>`()` functions detect a stage 2 Translation fault caused by erroneous configuration of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{SL2, SL0} and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.{SL2, SL0} fields.

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-719-AArch64-VAIsOutOfRange?lang=en#asl_func_aarch64_vaisoutofrange_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-719-AArch64-VAIsOutOfRange?lang=en#asl_func_aarch64_vaisoutofrange_4"><code>AArch64_VAIsOutOfRange</code></a>`()` detects a stage 1 Translation fault caused by VAs larger than the address input size configured. Similarly, <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-696-AArch64-IPAIsOutOfRange?lang=en#asl_func_aarch64_ipaisoutofrange_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-696-AArch64-IPAIsOutOfRange?lang=en#asl_func_aarch64_ipaisoutofrange_2"><code>AArch64_IPAIsOutOfRange</code></a>`()` detects a stage 2 Translation fault caused by the output of stage 1 being larger than the configured input size for stage 2.

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-701-AArch64-S1ContiguousBitFaults?lang=en#asl_func_aarch64_s1contiguousbitfaults_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-701-AArch64-S1ContiguousBitFaults?lang=en#asl_func_aarch64_s1contiguousbitfaults_2"><code>AArch64_S1ContiguousBitFaults</code></a>`()` detects a stage 1 Translation fault caused by a misprogrammed contiguous bit within a fetched descriptor.

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-710-AArch64-S2ContiguousBitFaults?lang=en#asl_func_aarch64_s2contiguousbitfaults_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-710-AArch64-S2ContiguousBitFaults?lang=en#asl_func_aarch64_s2contiguousbitfaults_2"><code>AArch64_S2ContiguousBitFaults</code></a>`()` detects a stage 2 Translation fault caused by a misprogrammed contiguous bit within a fetched descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PJBNQ</sub>  
<div id="pjbnq">

For more information, see function descriptions in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-673-aarch64-translation?lang=en#shared_pseudocode_aarch64_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-673-aarch64-translation?lang=en#shared_pseudocode_aarch64_translation">aarch64/translation</a>.

</div>

</div>
