##### ​D17.1.1
Non-invasive behavior

##### D17.1.1 Non-invasive behavior

Statistical Profiling is a non-invasive debug operation:

- While profiling is enabled, the operation and performance of the processing element (PE) must not be significantly impacted between sampled operations, that is, other than for writing out sample records and processing Profiling Buffer management events.

- The performance of the sampled operation and the performance of the PE in general must not be significantly impacted. The sample records are not written to memory until after the sampled operation has finished execution. However, this does not apply if the sample records are physical addresses for data access operations. In this case, the impact is <span class="small">IMPLEMENTATION DEFINED</span>.

- The profiling operation to write sample records must not be excessively impactful on the performance of the sampled operation or the performance of the PE generally.
