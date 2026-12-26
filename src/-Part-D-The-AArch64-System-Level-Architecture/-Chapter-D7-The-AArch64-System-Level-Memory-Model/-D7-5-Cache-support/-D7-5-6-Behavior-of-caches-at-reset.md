##### ​D7.5.6 Behavior of caches at reset

##### D7.5.6 Behavior of caches at reset

The behavior of caches at reset is as follows:

- All caches reset to <span class="small">IMPLEMENTATION DEFINED</span> states that might be <span class="small">UNKNOWN</span>.

- The Cacheability control fields described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci">Enabling and disabling the caching of memory accesses</a> reset to values that force all memory locations to be treated as Non-cacheable.

  > #### Note
  >
  > This applies only to the controls that apply to the Translation regime that is used by the Exception level and Security state entered on reset.

- An implementation can require the use of a specific cache initialization routine to invalidate its storage array before caching is enabled. The exact form of any required initialization routine is <span class="small">IMPLEMENTATION DEFINED</span>, and the routine must be documented clearly as part of the documentation of the device.

- If an implementation permits cache hits when the Cacheability control fields force all memory locations to be treated as Non-cacheable then the cache initialization routine must:

  - Provide a mechanism to ensure the correct initialization of the caches.

  - Be documented clearly as part of the documentation of the device.

  In particular, if an implementation permits cache hits when the Cacheability controls force all memory locations to be treated as Non-cacheable, and the cache contents are not invalidated at reset, the initialization routine must avoid any possibility of running from an uninitialized cache. It is acceptable for an initialization routine to require a fixed instruction sequence to be placed in a restricted range of memory.

- Arm recommends that whenever an invalidation routine is required, it is based on the cache maintenance instructions.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-1-TLB-behavior-at-reset?lang=en#mdsec_tlb_behavior_at_reset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-1-TLB-behavior-at-reset?lang=en#mdsec_tlb_behavior_at_reset">TLB behavior at reset</a>.
