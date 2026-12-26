##### ​K10.10.1
Granule Transition Flow

##### K10.10.1 Granule Transition Flow

The properties of the *Granule Transition Flow* (GTF) are:

1.  The GTF changes the *Physical Address Space* (PAS) association of a physical granule from a previous physical address space to a new physical address space.

2.  The GTF completes when the association of the physical granule with the new physical address space is observable.

3.  When the GTF completes, the following outcomes are guaranteed:

    - Writes to the previous physical address space do not become observable.

    - If the previous physical address space is Realm or Secure, then no accesses, including Speculative read accesses, to the previous physical address space can observe unscrubbed values from before the GTF.

    - If the previous physical address space is Realm or Secure then no instructions, including execution under Speculation, can observe unscrubbed values from before the GTF.

    - If the previous physical address space is Realm or Secure then no accesses to the granule in the new physical address space observe unscrubbed values.

4.  GTF outcomes are guaranteed by EL3 without relying on cooperative behavior of SW that has access to the previous physical address space (for example, software running at EL2) other than performing scrubbing operations where appropriate.

###### K10.10.1.1 Delegate

This sequence transitions the physical granule at address `addr` from Non-secure to Secure or Realm physical address space.

On implementations with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>, Root firmware must issue <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-10-DC-CIGDPAPA--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cigdpapa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-10-DC-CIGDPAPA--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cigdpapa"><code>DC CIGDPAPA</code></a> instead of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-18-DC-CIPAPA--Data-or-unified-Cache-line-Clean-and-Invalidate-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cipapa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-18-DC-CIPAPA--Data-or-unified-Cache-line-Clean-and-Invalidate-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cipapa"><code>DC CIPAPA</code></a>, to additionally clean and invalidate Allocation Tags associated with the affected locations.

> <span class="documents-figcap"> Example K10-31 </span>
>
> <div>
>
> </div>
>
>     Delegate(phys_addr* addr, PAS target_pas) {
>
>         // In order to maintain mutual distrust between Realm and Secure
>         // states, remove any data speculatively fetched into the target
>         // physical address space.
>         for (i = 0; i<granule_size; i+=cache_line_size)
>             DC_CIPAPA((addr+i)), target_p);
>
>         DSB(OSH);
>
>         write_gpt(addr, target_pas)
>         DSB(OSHST);
>
>         TLBI_RPALOS(addr, granule_size);
>         DSB(OSH)
>
>         for (i = 0; i<granule_size; i+=cache_line_size)
>             DC_CIPAPA((addr+i), PAS_Ns);
>
>         DSB(OSH);
>
>     }

###### K10.10.1.2 Undelegate

This sequence transitions the physical granule at address `addr` from Secure or Realm physical address space to Non-secure.

The sequence assumes that the EL2 software for Secure or Realm state has already scrubbed the appropriate locations.

On implementations with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>, Root firmware must issue <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-10-DC-CIGDPAPA--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cigdpapa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-10-DC-CIGDPAPA--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cigdpapa"><code>DC CIGDPAPA</code></a> instead of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-18-DC-CIPAPA--Data-or-unified-Cache-line-Clean-and-Invalidate-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cipapa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-18-DC-CIPAPA--Data-or-unified-Cache-line-Clean-and-Invalidate-by-PA-to-PoPA?lang=en#reg_aarch64_dc_cipapa"><code>DC CIPAPA</code></a>, to additionally clean and invalidate Allocation Tags associated with the affected locations.

> <span class="documents-figcap"> Example K10-32 </span>
>
> <div>
>
> </div>
>
>     Undelegate(phys_addr* addr, PAS current_pas)
>
>         // In order to maintain mutual distrust between Realm and Secure
>         // states, remove access now, in order to guarantee that writes
>         // to the currently-accessible physical address space will not
>         // later become observable.
>         write_gpt(addr, No_access);
>         DSB(OSHST;)
>         TLBI_RPALOS(addr, granule_size);
>         DSB (OSH);
>
>         // Ensure that the scrubbed data has made it past the PoPA
>         for (i = 0; i<granule_size; i+=cache_line_size)
>             DC_CIPAPA((addr+i), current_pas);
>
>         DSB(OSH);
>
>         // Ensure that GPC completes, non-coherent caches are properly flushed
>         TLBI_RPALOS(addr, granule_size);
>         DSB(OSH);
>
>
>         // Remove any data loaded speculatively in NS space from before the scrubbing
>         for (i = 0; i<granule_size; i+=cache_line_size)
>             DC_CIPAPA((addr+i), PAS_NS);
>
>         DSB(OSH);
>
>         write_gpt (addr, PAS_NS);
>         DSB(OSHST);
>
>         // Ensure that all agents observe the new NS configuration
>         TLBI_RPALOS(addr, granule_size);
>         DSB(OSH);
