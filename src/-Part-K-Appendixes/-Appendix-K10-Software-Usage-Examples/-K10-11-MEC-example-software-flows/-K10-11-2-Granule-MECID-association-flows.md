##### ​K10.11.2
Granule MECID association flows

##### K10.11.2 Granule MECID association flows

The properties required for the granule MECID association flows are:

1.  Granules are present in the Realm PA space by following the Granule Transition Flow.

    - Granules removed from the Realm PA space by the Granule Transition Flow do not require DC CIPAE operations.

2.  Granules that are not allocated to a Realm or used by Realm management software have the following properties:

    - The granule is not mapped by any translation table.

    - The granule’s cache lines are not present in any cache.

    - The granule may contain confidential data if the previously associated MECID is still valid.

3.  Realm management software will track the following:

    - MECID association with every granule, for example by tracking the Realm owner of each granule.

    - MECID validity and life cycle.

###### K10.11.2.1 Remove a granule from Realm

The following illustrates how to remove a granule from Realm.

> <span class="documents-figcap"> Example K10-35 </span>
>
> <div>
>
> </div>
>
>     RemoveGranule(phys_addr* addr){
>
>         ASSERT(IsAligned(addr, TG_size));
>         // Remove stage 2 mapping for granule
>         // including all TLBIs and DSBs
>         unmap_granule_EL10_S2(addr)
>         // Remove any R_EL2 stage 1 mappings if present
>         unmap_granule_EL20_S1(addr)
>
>         // Clean and invalidate granule to PoE
>         for (i = 0; i<granule_size; i+=cache_line_size)
>         DC_CIPAE((addr+i), REALM);
>
>         DSB(OSH);
>     }

> #### Note
>
> Unmapping can happen in bulk before the CMOs.

###### K10.11.2.2 Add a granule from Realm

The following example illustrates how to add a granule from Realm.

> <span class="documents-figcap"> Example K10-36 </span>
>
> <div>
>
> </div>
>
>     AddGranule(phys_addr* pa, ipa_addr+ ipa, old_MECID_state) {
>
>         if( old_MECID_state == live ) {
>             temp_va = map_granule_EL2_S1(pa, AMEC = 1 )
>
>             // Scrub pa granule of correlate-able contents
>             for (i = 0; i<granule_size; i+=cache_line_size)
>                 DC_ZVA(temp_va+i); // or writing random data instead of ZVA is acceptable
>
>             unmap_granule_EL2_S1(pa)
>
>             // Assume a constant MECID value when operating on a Realm VM
>             // where MECID_A_EL2 == VMECID_P_EL2
>             // no need for additional CMOs after the scrub operation
>         }
>         // Add stage 2 mapping for pa granule
>         map_granule_EL10_S2(ipa,pa)
>     }

> #### Note
>
> Scrubbing can happen in bulk before granule mapping.

###### K10.11.2.3 Enable of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC can be enabled from either:

- EL3 software, since EL2 is out-of-context.

- EL2 software if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-134-MECID-P0-EL2--Primary-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-134-MECID-P0-EL2--Primary-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p0_el2">MECID_P0_EL2</a> == 0 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-135-MECID-P1-EL2--Primary-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-135-MECID-P1-EL2--Primary-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p1_el2">MECID_P1_EL2</a> == 0, to match the default MECID of zero.

###### K10.11.2.4 Update AMEC value in a descriptor

Changing the AMEC bit is a destructive operation to the memory contents of that granule.

The `RemoveGranule()` flow should be applied to the granule before remapping with a new AMEC value, and in the general case, software is required to follow a break before make procedure when changing the AMEC value.

###### K10.11.2.5 Update Primary MECID register

Primary MECID registers can be safely updated in the following situations:

- By a higher exception level.

- For Realm EL2 the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-134-MECID-P0-EL2--Primary-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-134-MECID-P0-EL2--Primary-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_p0_el2">MECID_P0_EL2</a> value of zero can be chosen, in order to align with the default MECID of zero, before enabling <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC.

###### K10.11.2.6 Update Alternate MECID register

Alternate MECID registers can be safely updated when there are no valid translations associated with the MECID and the TLBs with AMEC = 1 have been invalidated.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC0 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC1 are provided to allow Realm EL2 software to update MECID_A0_EL2 or MECID_A1_EL2 respectively, by preventing any subsequent TTD.AMEC == 1 translations.

###### K10.11.2.7 MECID reuse and reset of MECID tweak value

Resetting the MECID tweak value is a <span class="small">IMPLEMENTATION DEFINED</span> function provided by EL3 firmware. The MECID tweak will be assigned a new value, unique within the current boot session.

Resetting a MECID tweak is destructive to all memory contents associated with the previous tweak value.

To guarantee data destruction and prepare all granules previously associated with a MECID for reuse, the granules should be either:

- Transitioned to the Non-secure PA space using the EL3 Granule Transition Flow.

- Processed using the `RemoveGranule()` flow.
