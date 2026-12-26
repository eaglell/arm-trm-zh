#### ​H6.2 Power domains and debug

#### H6.2 Power domains and debug

Arm A-profile external debug has two logical power domains, each with its own reset:

- The Debug power domain contains the interface between the PE and the external debugger, and is powered up whenever an external debugger is connected to the SoC. It remains powered up while the external debugger is connected. When the Core power domain is completely off or in a low-power state, a debugger is permitted to access a register that is implemented in the Debug power domain. Registers in this domain are reset by an External Debug reset.

- The Core power domain contains the rest of the PE, and might be allowed to power up and power down independently of the Debug power domain.

> #### Note
>
> - The model of two logical power domains has an impact on the reset and access permission requirements of the debug programmers’ model.
>
> - The power domains are described as logical because the architecture defines the requirements but does not require two physical power domains. Any power domain split that meets the requirements of the programmers’ model is a valid implementation.

The Core power domain contains several types of registers:

- Non-debug logic refers to all registers and logic that are not associated with debug.

- Self-hosted debug logic refers to registers and logic associated solely with the self-hosted debug aspects of the architecture.

- Shared debug logic refers to registers and logic associated with both the self-hosted and external debug aspects of the architecture.

- External debug logic refers to registers and logic associated solely with the external debug aspects of the architecture.

For information about which groups of registers and components are in each power domain, and which registers change power domain if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, see:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-6-External-debug-interface-registers/-H8-6-1-Access-permissions-for-the-External-debug-interface-registers?lang=en#h8cihiijjj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-6-External-debug-interface-registers/-H8-6-1-Access-permissions-for-the-External-debug-interface-registers?lang=en#h8cihiijjj">Access permissions for the External debug interface registers</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-7-Cross-trigger-interface-registers?lang=en#cihgfibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-7-Cross-trigger-interface-registers?lang=en#cihgfibi">Cross-trigger interface registers</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-2-Management-register-access-permissions?lang=en#cihjgieg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-2-Management-register-access-permissions?lang=en#cihjgieg">Management register access permissions</a>.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-4-Access-permissions-for-external-views-of-the-Performance-Monitors?lang=en#chdeiief" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors/-I3-1-About-the-external-interface-to-the-Performance-Monitors-registers/-I3-1-4-Access-permissions-for-external-views-of-the-Performance-Monitors?lang=en#chdeiief">Access permissions for external views of the Performance Monitors</a>.
