##### ​H5.1.2 Implementation with CTIv2

##### H5.1.2 Implementation with CTIv2

If the CTI implemented is CTIv2 then:

- The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-17-CTIDEVARCH--CTI-Device-Architecture-register?lang=en#reg_ext_ctidevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-17-CTIDEVARCH--CTI-Device-Architecture-register?lang=en#reg_ext_ctidevarch">CTIDEVARCH</a>, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0">CTIDEVAFF0</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-16-CTIDEVAFF1--CTI-Device-Affinity-register-1?lang=en#reg_ext_ctidevaff1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-16-CTIDEVAFF1--CTI-Device-Affinity-register-1?lang=en#reg_ext_ctidevaff1">CTIDEVAFF1</a> registers must be implemented.

- If the channel gate function is implemented, it applies to both input and output channels.

- The input channel gate function must be implemented if either of the following is true:

  - The CTM is implemented and the architecture variant is Armv8.5 or higher.

  - The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-17-CTIDEVARCH--CTI-Device-Architecture-register?lang=en#reg_ext_ctidevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-17-CTIDEVARCH--CTI-Device-Architecture-register?lang=en#reg_ext_ctidevarch">CTIDEVARCH</a>.REVISION field reads as `0b0001` or higher.

Implementation of CTIv2 features in architecture variants below Armv8.5 is <span class="small">OPTIONAL</span>, but Arm recommends that CTIv2 is implemented, CTIv2 must be implemented from Armv8.5.
