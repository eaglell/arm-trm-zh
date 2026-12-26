##### ​G2.3.1 Enabling debug exceptions

##### G2.3.1 Enabling debug exceptions

A debug exception can only be taken if all of the following are true:

- The OS Lock is unlocked.

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == FALSE.

- The debug exception is enabled from the current Privilege level.

- The debug exception is enabled from the current Security state.

<!-- -->

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#tbl_g2bcgbdede" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#tbl_g2bcgbdede">Table G2-5</a> shows when debug exceptions are enabled from the current Privilege level.

<div>

| Current Privilege level | Breakpoint Instruction exceptions | All other debug exceptions |
|-------------------------|-----------------------------------|----------------------------|
| PL2                     | Enabled                           | Disabled                   |
| PL1                     | Enabled                           | Enabled                    |
| PL0                     | Enabled                           | Enabled                    |

Table G2-5 Whether debug exceptions are enabled from the current Privilege level

</div>

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#tbl_babcahha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#tbl_babcahha">Table G2-6</a> shows when debug exceptions are enabled from the current Security state.

<div>

<table id="tbl_babcahha">
<caption>Table G2-6 Whether debug exceptions are enabled from the current Security state</caption>
<thead>
<tr class="header">
<th>Current Security state</th>
<th>Breakpoint Instruction exceptions</th>
<th>All other debug exceptions</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Non-secure</td>
<td>Enabled</td>
<td>Enabled from PL1 and PL0 only.</td>
</tr>
<tr class="even">
<td>Secure</td>
<td>Enabled</td>
<td><p>Depends on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-35-SDCR--Secure-Debug-Control-Register?lang=en#reg_aarch32_sdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-35-SDCR--Secure-Debug-Control-Register?lang=en#reg_aarch32_sdcr">SDCR</a>.SPD and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder">SDER</a>.SUIDEN.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-2-Disabling-debug-exceptions-from-Secure-state?lang=en#bcgdfaei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-2-Disabling-debug-exceptions-from-Secure-state?lang=en#bcgdfaei">Disabling debug exceptions from Secure state</a>.</p></td>
</tr>
</tbody>
</table>

Table G2-6 Whether debug exceptions are enabled from the current Security state

</div>
