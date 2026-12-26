#### ​G1.9 AArch32 state PE modes

#### G1.9 AArch32 state PE modes

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#tbl_cihghdgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#tbl_cihghdgi">Table G1-5</a> shows the PE modes defined by the Arm architecture, for execution in AArch32 state. In this table:

- The *PE mode* column gives the name of each mode and the abbreviation used, for example, in the general-purpose register name suffixes used in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers?lang=en#chdceeeed0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers?lang=en#chdceeeed0">AArch32 general-purpose registers, the PC, and the Special-purpose registers</a>.

- The *Encoding* column gives the corresponding <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.M field.

- The *Exception level* column gives the Exception level at which the mode is implemented, including dependencies on the current Security state and on whether EL3 is using AArch32, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-2-Exception-levels?lang=en#g1beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-2-Exception-levels?lang=en#g1beiegadj">Exception levels</a>.

<div>

<table id="tbl_cihghdgi">
<caption>Table G1-5 AArch32 PE modes</caption>
<thead>
<tr class="header">
<th colspan="2">PE mode</th>
<th>Encoding</th>
<th>Security state</th>
<th>Exception level</th>
<th>Implemented</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>User</td>
<td>usr</td>
<td>10000</td>
<td>Both</td>
<td>EL0</td>
<td>Always</td>
</tr>
<tr class="even">
<td>FIQ</td>
<td>fiq</td>
<td>10001</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
<tr class="odd">
<td>IRQ</td>
<td>irq</td>
<td>10010</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
<tr class="even">
<td>Supervisor</td>
<td>svc</td>
<td>10011</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
<tr class="odd">
<td>Monitor</td>
<td>mon</td>
<td>10110</td>
<td>Secure</td>
<td>EL3</td>
<td>If EL3 implemented and using AArch32</td>
</tr>
<tr class="even">
<td>Abort</td>
<td>abt</td>
<td>10111</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
<tr class="odd">
<td>Hyp</td>
<td>hyp</td>
<td>11010</td>
<td>Non-secure</td>
<td>EL2</td>
<td>If EL2 implemented and using AArch32</td>
</tr>
<tr class="even">
<td>Undefined</td>
<td>und</td>
<td>11011</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
<tr class="odd">
<td>System</td>
<td>sys</td>
<td>11111</td>
<td><p>Non-secure</p>
<p>Secure</p></td>
<td><p>EL1</p>
<p>EL1 or EL3<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#fn_tbl_cihghdgi_a"><sup>a</sup></a></p></td>
<td>Always</td>
</tr>
</tbody>
</table>

Table G1-5 AArch32 PE modes

<div>

<span id="fn_tbl_cihghdgi_a">a.</span> EL3 if EL3 is using AArch32. EL1 if EL3 is using AArch64 and EL1 is using AArch32.

</div>

</div>

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is not supported if EL2 is using AArch32.

Mode changes can be made under software control, or can be caused by an external or internal exception.
