##### ​C6.2.403 STLLR

##### C6.2.403 STLLR

Store LORelease register

This instruction stores a 32-bit word or a 64-bit doubleword to a memory location, from a register. The instruction also has memory ordering semantics as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-11-LoadLOAcquire--StoreLORelease?lang=en#beijdijg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-11-LoadLOAcquire--StoreLORelease?lang=en#beijdijg">Load LOAcquire, Store LORelease</a>. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### No offset

###### (FEAT_LOR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a71?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a71" />

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    STLLR  <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    STLLR  <Xt>, [<Xn|SP>{, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LOR) then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 8 << UInt(size);
    let acquire : boolean = FALSE;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_stllr_wtorwzr__4">​</a>

Is the 32-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stllr_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_stllr_xtorxzr__11">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    let accdesc : AccessDescriptor = CreateAccDescLOR(MemOp_STORE, tagchecked, acquire, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    Mem{datasize}(address, accdesc) = X{datasize}(t);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
