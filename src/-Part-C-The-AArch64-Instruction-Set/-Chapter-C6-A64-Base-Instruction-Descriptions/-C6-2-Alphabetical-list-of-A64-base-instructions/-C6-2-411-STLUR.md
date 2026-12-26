##### ​C6.2.411
STLUR

##### C6.2.411 STLUR

Store-release register (unscaled)

This instruction calculates an address from a base register value and an immediate offset, and stores a 32-bit word or a 64-bit doubleword to the calculated address, from a register.

The instruction has memory ordering semantics as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Load-AcquirePC, and Store-Release</a>

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### Unscaled offset

###### (FEAT_LRCPC2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e84?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e84" />

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    STLUR  <Wt>, [<Xn|SP>{, #<simm>}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    STLUR  <Xt>, [<Xn|SP>{, #<simm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LRCPC2) then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = UInt(size);
    let offset : bits(64) = SignExtend{64}(imm9);
    let n : integer = UInt(Rn);
    let t : integer = UInt(Rt);
    let datasize : integer{} = 8 << scale;
    let acquire : boolean = FALSE;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_stlur_gen_wtorwzr__4">​</a>

Is the 32-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stlur_gen_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<simm\>  
<a href="" id="isa_stlur_gen_simm">​</a>

Is the optional signed immediate byte offset, in the range -256 to 255, defaulting to 0 and encoded in the “imm9” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_stlur_gen_xtorxzr__11">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    let accdesc : AccessDescriptor = CreateAccDescAcqRel(MemOp_STORE, tagchecked, acquire, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    Mem{datasize}(address, accdesc) = X{datasize}(t);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
