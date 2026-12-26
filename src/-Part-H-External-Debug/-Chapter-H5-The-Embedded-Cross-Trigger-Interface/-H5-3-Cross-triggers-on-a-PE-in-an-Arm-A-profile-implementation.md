#### ​H5.3 Cross-triggers on a PE in an Arm
A-profile implementation

#### H5.3 Cross-triggers on a PE in an Arm A-profile implementation

An A-Profile PE must include a Cross-Trigger interface, and the implementation must include at least the input and output triggers defined in this architecture. The number of channels in the Cross-Trigger matrix is <span class="small">IMPLEMENTATION DEFINED</span>, but there must be a minimum of three. Software can read <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.NUMCHAN to discover the number of implemented channels.

The CTM must connect to all PEs in the same Inner Shareability domain as the PE that includes the Cross-Trigger interface, but can also connect to additional PEs. Arm strongly recommends that the CTM connects all PEs implementing a CTI in the system. This includes other PEs that can be connected using a CoreSight CTI module.

> #### Note
>
> In a uniprocessor system the CTM is <span class="small">OPTIONAL</span>. In a multiprocessor system the CTM is required. The CTM might be connected other CTI modules for non-PEs, such as triggers for system visibility components. Arm recommends that the CTM is implemented.

Any CTI connected to a PE that is not an Arm PE must implement at least:

- The Debug request trigger event.

- The Restart trigger event.

- The Cross-halt trigger event.

For more information about the CTI, see the *CoreSight™ SoC Technical Reference Manual*. Arm architecture refines the generic CTI by defining roles for each of the implemented input and output triggers.
