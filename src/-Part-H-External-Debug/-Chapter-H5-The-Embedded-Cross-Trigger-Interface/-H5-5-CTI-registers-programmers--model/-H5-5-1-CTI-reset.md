##### ​H5.5.1 CTI reset

##### H5.5.1 CTI reset

An External Debug reset resets the CTI. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-8-External-debug-register-resets?lang=en#cihcffcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-8-External-debug-register-resets?lang=en#cihcffcg">External debug register resets</a> for details of CTI register resets. All CTI output triggers and output channels are deasserted on an External Debug reset.

> #### Note
>
> An indirect read of an output trigger might not observe the deasserted state until the processor is Cold reset. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>.
