##### ​C6.2.438
STTNP

##### C6.2.438 STTNP

Store unprivileged pair of registers, with non-temporal hint

This instruction calculates an address from a base register value and an immediate offset, and stores two 64-bit doublewords to the calculated address, from two registers. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>. For information about non-temporal pair instructions, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-5-Load-store-non-temporal-pair?lang=en#cegjcgdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-5-Load-store-non-temporal-pair?lang=en#cegjcgdf">Load/Store non-temporal pair</a>.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2()</a>.{E2H, TGE} is `'11'`.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

###### Signed offset

###### (FEAT_LSUI)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a99a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a99a" />

</div>

###### Encoding

<div>

    STTNP  <Xt1>, <Xt2>, [<Xn|SP>{, #<imm>}]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSUI) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let t2 : integer{} = UInt(Rt2);
    let n : integer{} = UInt(Rn);
    let nontemporal : boolean = TRUE;
    let datasize : integer{} = 64;
    let offset : bits(64) = LSL(SignExtend{64}(imm7), 3);
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Xt1\>  
<a href="" id="isa_sttnp_gen_xt1orxzr">​</a>

Is the 64-bit name of the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xt2\>  
<a href="" id="isa_sttnp_gen_xt2orxzr">​</a>

Is the 64-bit name of the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_sttnp_gen_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_sttnp_gen_imm__5">​</a>

Is the optional signed immediate byte offset, a multiple of 8 in the range -512 to 504, defaulting to 0 and encoded in the “imm7” field as \<imm\>/8.

###### Operation

<div>

    var address : bits(64);
    let privileged : boolean = AArch64_IsUnprivAccessPriv();
    let ispair : boolean = TRUE;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_STORE, nontemporal, privileged,
                                                      tagchecked, ispair, t, t2);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    let data : bits(2*datasize) = (if BigEndian(accdesc.acctype)
                                        then X{datasize}(t) :: X{datasize}(t2)
                                        else X{datasize}(t2) :: X{datasize}(t));
    Mem{2*datasize}(address, accdesc) = data;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
