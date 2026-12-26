##### ​G4.6.2 Parity or ECC error reporting,
FEAT_RAS not implemented

##### G4.6.2 Parity or ECC error reporting, FEAT_RAS not implemented

The Arm architecture supports the reporting of both synchronous and asynchronous parity or ECC errors from the cache systems. It is <span class="small">IMPLEMENTATION DEFINED</span> what parity or ECC errors in the cache systems, if any, result in synchronous or asynchronous parity or ECC errors.

A fault code is defined for reporting parity or ECC errors, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation?lang=en#chdiaafi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation?lang=en#chdiaafi">Exception reporting in a VMSAv8-32 implementation</a>. However when parity or ECC error reporting is implemented it is <span class="small">IMPLEMENTATION DEFINED</span> whether a parity or ECC error is reported using the assigned fault code, or using another appropriate encoding.

For all purposes other than the Fault status encoding, parity or ECC errors are treated as External aborts.
