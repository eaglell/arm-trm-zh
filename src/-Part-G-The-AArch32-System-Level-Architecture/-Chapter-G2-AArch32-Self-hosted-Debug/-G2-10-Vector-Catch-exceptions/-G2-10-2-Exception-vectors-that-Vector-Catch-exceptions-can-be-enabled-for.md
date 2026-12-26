##### ​G2.10.2 Exception vectors that Vector Catch
exceptions can be enabled for

##### G2.10.2 Exception vectors that Vector Catch exceptions can be enabled for

When the PE takes an exception, the exception vector is contained in a *vector table* at the Privilege level the exception is taken to.

Depending on the Security state and AArch32 mode the exception is taken to, when the exception is taken, the vector table used is the table that contains one of:

- *Local exception vectors*.

- *Non-secure Local exception vectors*.

- *Secure Local exception vectors*.

- *Hyp exception vectors*.

- *Monitor exception vectors*.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_bcgfafec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_bcgfafec">Table G2-21</a> shows which vector tables are implemented for different implementations. In the table:

- A dash, -, means that the Exception level is not implemented.

- 64 means that the Exception level is using AArch64.

- 32 means that the Exception level is using AArch32.

<div>

<table id="tbl_bcgfafec">
<caption>Table G2-21 Vector tables implemented for different implementations</caption>
<thead>
<tr class="header">
<th colspan="4">Implementation</th>
<th rowspan="2">Vector table or tables implemented</th>
</tr>
<tr class="odd">
<th>EL0</th>
<th>EL1</th>
<th>EL2</th>
<th>EL3</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="8">32</td>
<td rowspan="8">32</td>
<td>-</td>
<td>-</td>
<td>Local exception vectors.</td>
</tr>
<tr class="even">
<td>64</td>
<td>-</td>
<td>Non-secure Local exception vectors.</td>
</tr>
<tr class="odd">
<td>32</td>
<td>-</td>
<td><p>Non-secure Local exception vectors.</p>
<p>Hyp exception vectors.</p></td>
</tr>
<tr class="even">
<td>-</td>
<td>64</td>
<td><p>Secure Local exception vectors.</p>
<p>Non-secure Local exception vectors.</p></td>
</tr>
<tr class="odd">
<td>-</td>
<td>32</td>
<td><p>Secure Local exception vectors.</p>
<p>Non-secure Local exception vectors.</p>
<p>Monitor exception vectors.</p></td>
</tr>
<tr class="even">
<td>64</td>
<td>64</td>
<td><p>Secure Local exception vectors.</p>
<p>Non-secure Local exception vectors.</p></td>
</tr>
<tr class="odd">
<td>32</td>
<td>64</td>
<td><p>Secure Local exception vectors.</p>
<p>Non-secure Local exception vectors.</p>
<p>Hyp exception vectors.</p></td>
</tr>
<tr class="even">
<td>32</td>
<td>32</td>
<td><p>Secure Local exception vectors.</p>
<p>Non-secure Local exception vectors.</p>
<p>Hyp exception vectors.</p>
<p>Monitor exception vectors.</p></td>
</tr>
</tbody>
</table>

Table G2-21 Vector tables implemented for different implementations

</div>

For example, in an AArch32-only implementation that includes EL0, EL1, and EL3, when the PE takes an exception to Monitor mode, it uses the vector table containing Monitor exception vectors.

The tables that follow show the vectors that Vector Catch exceptions can be enabled for, and their corresponding vector catch enable bits in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR</a>:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_cjajbeia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_cjajbeia">Table G2-22</a> shows the Local exception vectors, Secure Local exception vectors, and Non-secure Local exception vectors that Vector Catch exceptions can be enabled for.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_cjaigcbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#tbl_cjaigcbh">Table G2-23</a> shows the Monitor exception vectors that Vector Catch exceptions can be enabled for.

The architecture does not provide vector catch enable bits for the Hyp exception vectors.

<div>

| Vector catch enable bit                 |                                    | Exception type(s)                     | Local exception vectors                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-----------------------------------------|------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Local or Secure Local exception vectors | Non-secure Local exception vectors |                                       | Normal. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.V is 0.<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#fn_tbl_cjajbeia_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#fn_tbl_cjajbeia_a"><sup>a</sup></a> | High. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.V is 1. |
| SF                                      | NSF                                | FIQ or Virtual FIQ                    | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_001C`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_001C`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| SI                                      | NSI                                | IRQ or Virtual IRQ                    | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_0018`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_0018`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| SD                                      | NSD                                | Data Abort, SError, or Virtual SError | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_0010`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_0010`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| SP                                      | NSP                                | Prefetch Abort                        | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_000C`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_000C`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| SS                                      | NSS                                | Supervisor Call                       | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_0008`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_0008`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| SU                                      | NSU                                | Undefined Instruction                 | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> + `0x0000_0004`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `0xFFFF_0004`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

Table G2-22 Local exception vectors that Vector Catch exceptions can be enabled for

<div>

<span id="fn_tbl_cjajbeia_a">a.</span> If EL3 is implemented and is using AArch32, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> is banked. The Secure Local exception vectors use <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a>S and the Non-secure Local Exception vectors use <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a>NS.

</div>

</div>

<div>

| Vector catch enable bit | Exception type(s)    | Monitor exception vectors                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MF                      | FIQ                  | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> + `0x0000_001C` |
| MI                      | IRQ                  | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> + `0x0000_0018` |
| MD                      | Data Abort or SError | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> + `0x0000_0010` |
| MP                      | Prefetch Abort       | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> + `0x0000_000C` |
| MS                      | Secure Monitor Call  | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> + `0x0000_0008` |

Table G2-23 Monitor exception vectors that Vector Catch exceptions can be enabled for

</div>

> #### Note
>
> There is no vector catch enable bit for Monitor trap exceptions.
