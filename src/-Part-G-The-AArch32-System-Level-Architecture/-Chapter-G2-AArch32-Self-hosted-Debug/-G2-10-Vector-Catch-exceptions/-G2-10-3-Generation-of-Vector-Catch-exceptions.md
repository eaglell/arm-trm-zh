##### ​G2.10.3 Generation of Vector Catch
exceptions

##### G2.10.3 Generation of Vector Catch exceptions

How Vector Catch exceptions are generated depends on which form is implemented:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgbejfi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgbejfi">Address-matching form</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgcgbeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgcgbeg">Exception-trapping form</a>.

###### G2.10.3.1 Address-matching form

The PE compares the virtual address of each instruction in the program flow is with some or all of the addresses in the enabled vector catch set, as follows:

- If EL3 is not implemented, the enabled vector catch set contains only Local exception vectors. The PE compares the virtual address of each instruction in the program flow, including those executed at EL0, with all addresses in the enabled vector catch set.

- If EL3 is implemented, the enabled vector catch set might contain one or more of the following:

  - Monitor exception vectors, if EL3 is using AArch32.

  - Secure Local exception vectors.

  - Non-secure Local exception vectors.

  In this case, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#tbl_bcgfhjbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#tbl_bcgfhjbc">Table G2-24</a> shows which addresses, in the enabled vector catch set, the virtual address of each instruction in the program flow is compared with.

  <div>

  | EL3 is using | For exceptions taken to:                                     |                                    |
  |--------------|--------------------------------------------------------------|------------------------------------|
  |              | Secure PL1 modes                                             | Non-secure PL1 modes               |
  | AArch64      | Secure Local exception vectors                               | Non-secure Local exception vectors |
  | AArch32      | Secure Local exception vectors and Monitor exception vectors |                                    |

  Table G2-24 Comparisons made if the implementation includes EL3

  </div>

For example, for exceptions taken to a Secure PL1 mode when EL3 is using AArch64, the virtual address of each instruction in the program flow is compared with each Secure Local exception vector in the enabled vector catch set.

For each instruction in the program flow, the PE tests for any possible Vector Catch exceptions before executing the instruction. If a match occurs, a Vector Catch exception is generated when the instruction is committed for execution, regardless of all of the following:

- Whether the instruction passes its Condition code check.

- Whether the instruction is executed as part of exception entry.

- If EL2 is implemented, what <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{IMO, FMO, AMO} are set to.

- If EL3 is implemented, what <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.{IRQ, FIQ, EA} are set to.

###### G2.10.3.2 Exception-trapping form

When the PE takes an exception, it tests whether the exception is by branching to an exception vector in a subset of the enabled vector catch set, as follows:

- If EL3 is not implemented, the enabled vector catch set contains only Local exception vectors. The PE tests whether the exception is by branching to any address in the enabled vector catch set.

- If EL3 is implemented, the enabled vector catch set might contain one or more of the following:

  - Monitor exception vectors, if EL3 is using AArch32.

  - Secure Local exception vectors.

  - Non-secure Local exception vectors.

  In this case, the PE tests whether the exception is by branching to a vector in one of the subsets that <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#tbl_bcghidge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#tbl_bcghidge">Table G2-25</a> shows. In the table, n/a means not applicable.

<div>

| EL3 is using | For exceptions taken to:  |                                |                                    |
|--------------|---------------------------|--------------------------------|------------------------------------|
|              | Monitor mode              | Other Secure PL1 modes         | Non-secure PL1 modes               |
| AArch64      | n/a                       | Secure Local exception vectors | Non-secure Local exception vectors |
| AArch32      | Monitor exception vectors |                                |                                    |

Table G2-25 Subsets that the PE tests within if EL3 is implemented

</div>

For example, for an exception taken to a Secure PL1 mode when EL3 is using AArch64, the PE tests whether the exception is by branching to any of the Secure Local exception vectors in the enabled vector address set.

If the exception is by branching to a vector in the subset, a Vector Catch exception is generated as part of exception entry. That is, a Vector Catch exception is generated instead of the exception handler executing its first instruction.
