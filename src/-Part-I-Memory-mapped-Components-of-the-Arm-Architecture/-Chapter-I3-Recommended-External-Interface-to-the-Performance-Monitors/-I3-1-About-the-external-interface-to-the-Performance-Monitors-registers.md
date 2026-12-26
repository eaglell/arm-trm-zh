#### ​I3.1 About the external interface to the
Performance Monitors registers

#### I3.1 About the external interface to the Performance Monitors registers

Arm recommends that:

- An implementation provides the <span class="small">OPTIONAL</span> external debug interface to the Performance Monitors registers, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext">FEAT_PMUv3_EXT</a>.

  > #### Note
  >
  > A debugger can use this interface to access counters in the Performance Monitors.

- The implementation includes the <span class="small">OPTIONAL</span> support for memory-mapped access to the External debug interface.

  > #### Note
  >
  > - Software running on any PE in a system can use this interface to access counters in the Performance Monitors.
  >
  > - Privileged software should use the MMU to control access to this interface.

- The external debug interface is implemented as defined in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface?lang=en#cacbjead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface?lang=en#cacbjead">Recommended External Debug Interface</a>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64">FEAT_PMUv3_EXT64</a>, the 64-bit external PMU programmers’ model extension is implemented, all Performance Monitors registers are 64-bit except the 32-bit CoreSight management registers.

The following sections describe the memory-mapped views of the Performance Monitors registers:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-2-Differences-in-the-external-views-of-the-Performance-Monitors-registers?lang=en#chdgaaia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-2-Differences-in-the-external-views-of-the-Performance-Monitors-registers?lang=en#chdgaaia">Differences in the external views of the Performance Monitors registers</a>.
- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-3-Synchronization-of-changes-to-the-memory-mapped-views?lang=en#chdfeiea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-3-Synchronization-of-changes-to-the-memory-mapped-views?lang=en#chdfeiea">Synchronization of changes to the memory-mapped views</a>.
- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-4-Access-permissions-for-external-views-of-the-Performance-Monitors?lang=en#chdeiief" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-4-Access-permissions-for-external-views-of-the-Performance-Monitors?lang=en#chdeiief">Access permissions for external views of the Performance Monitors</a>.

<!-- -->

<!-- -->

In this section, unless the context explicitly indicates otherwise, any reference to *a memory-mapped view* applies equally to a register view using:

- An access through an external debug interface.

- A memory-mapped access.
