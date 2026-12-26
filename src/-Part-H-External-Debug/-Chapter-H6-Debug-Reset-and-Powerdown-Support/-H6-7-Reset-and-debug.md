#### ​H6.7 Reset and debug

#### H6.7 Reset and debug

All registers in the Core power domain are either:

- Reset by both a Cold and a Warm reset.

- Reset only by a Cold reset and are not changed by a Warm reset.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains">Resets and power domains</a>.

All registers in the Debug power domain are reset by an External Debug reset.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu">FEAT_SPMU</a> is implemented, the reset signals for a System PMU are <span class="small">IMPLEMENTATION DEFINED</span>.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-7-Reset-and-debug?lang=en#fig_chdeiahd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-7-Reset-and-debug?lang=en#fig_chdeiahd">Figure H6-1</a> shows this reset scheme. The following three reset signals are an example implementation of the reset scheme:

- **CORERESET**, which must be asserted for a Warm reset.

- **CPUPORESET**, which must be asserted for a Cold reset.

- **PRESETDBG**, which must be asserted for an External Debug reset.

As shown in the figure, the external debug logic is split between the Debug power domain and the Core power domain.

<div id="fig_chdeiahd" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H6-1 Power and reset domains</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4cd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4cd" alt="Power and reset domains" />

</div>

For more information about power domains and power states, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg">Power domains and debug</a>.

When power is first applied to the Debug power domain, **PRESETDBG** must be asserted.

When power is first applied to the Core power domain, **CPUPORESET** must be asserted.

> #### Note
>
> In this scheme, logic in the Warm reset domain is reset by asserting either **CORERESET** or **CPUPORESET**. This implies a particular implementation style that permits these approaches.

**CPUPORESET** is not normally asserted on moving from a low-power state, where power has not been removed, to a full-power state. This can occur, for example, on exiting a low-power retention state. See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-5-Emulating-low-power-states?lang=en#chddfhhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-5-Emulating-low-power-states?lang=en#chddfhhh">Emulating low-power states</a> and the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-46-EDPRSR--External-Debug-Processor-Status-Register?lang=en#reg_ext_edprsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-46-EDPRSR--External-Debug-Processor-Status-Register?lang=en#reg_ext_edprsr">EDPRSR</a> register description.
