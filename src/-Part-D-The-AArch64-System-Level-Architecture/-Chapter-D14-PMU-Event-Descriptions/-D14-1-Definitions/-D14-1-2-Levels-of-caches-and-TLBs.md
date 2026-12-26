##### ​D14.1.2 Levels of caches and TLBs

##### D14.1.2 Levels of caches and TLBs

The mapping of levels of cache and TLB to the PMU events is <span class="small">IMPLEMENTATION DEFINED</span>. Although <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR</a> define the implemented levels of cache, these are not required to correspond with the levels of cache defined for PMU events. The architecture does not provide any way of determining implemented levels of TLB. Also, many implementations include structures that provide some caching at a higher level than the level 1 caches or TLBs. Typically, these structures, that might be called Level 0 caches, or mini caches, or micro caches, are invisible to software. The <span class="small">IMPLEMENTATION SPECIFIC</span> nature of cache and TLB implementations mean that, in general, PMU event counts cannot be used reliably to make direct comparisons between different implementations, and Arm recommends the following implementation guidelines:

- If L3D_CACHE events are implemented, then L2D_CACHE and if applicable L2I_CACHE events should be implemented.

- If L2D_CACHE events are implemented, then L1D_CACHE and if applicable L1I_CACHE events should be implemented.

- If L2I_CACHE events are implemented, then L1I_CACHE events should be implemented.

- Where the Last Level of cache is also the Level 3 or Level 2 unified cache, the LL_CACHE events should be implemented in preference to the L3D_CACHE or L2D_CACHE events as applicable.

- For the Level \<n\> cache, where \<n\> = 1 or \<n\> = 2:

  - If the Level \<n\> cache is unified, but the cache can disambiguate between Data and Instruction accesses to the cache, then both the L\<n\>D_CACHE and L\<n\>I_CACHE events should be implemented.

  - If the cache is unified and the cache cannot disambiguate between Data and Instruction accesses, then only the L\<n\>D_CACHE should be implemented, counting all accesses.

This final property is <span class="small">IMPLEMENTATION DEFINED</span>.

If an implementation uses separate caching structures to cache the GCS data and translations, the implementation might be capable of separately tracking the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a>es and their translations in the caches and TLBs. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-4-Tracking-the-Guarded-Control-Stack-data-accesses?lang=en#babbjcifc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-4-Tracking-the-Guarded-Control-Stack-data-accesses?lang=en#babbjcifc2">Tracking the Guarded Control Stack data accesses</a> for more information.

N1\_\*, N2\_\*, N3\_\*, and N4\_\* events are defined for identifying the *non-uniform memory access* (NUMA) distance for data returned directly from caches and memory, with support for:

- Up to four NUMA distance levels.

- Up to three cache types at each level.

- Up to three memory types at each level.

- Cache snoop responses at each level.

The NUMA distance indicates the relative distance that the return data has traveled. The NUMA distance is a relative distance that is defined at the system level, allowing flexibility of use for different systems that may have different levels of hierarchy. The interpretation of NUMA distance is <span class="small">IMPLEMENTATION DEFINED</span>, and should be the same for all PEs in the base system.

The mapping of NUMA distance values to LOCAL and REMOTE events is <span class="small">IMPLEMENTATION DEFINED</span>.

The definition of memory types in the system is <span class="small">IMPLEMENTATION DEFINED</span>, but must be broadly similar for all devices in the system.
