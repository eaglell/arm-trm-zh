##### ​C7.2.220
LDAP1 (SIMD&FP)

##### C7.2.220 LDAP1 (SIMD&FP)

Load-acquire RCpc one single-element structure to one lane of one register

This instruction loads a single-element structure from memory and writes the result to the specified lane of the SIMD&FP register without affecting the other bits of the register.

The instruction has memory ordering semantics, as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Load-AcquirePC, and Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### 64-bit

###### (FEAT_AdvSIMD && FEAT_LRCPC3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa78?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa78" />

</div>

###### Encoding

<div>

    LDAP1  { <Vt>.D }[<index>], [<Xn|SP>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_LRCPC3) then
        EndOfDecode(Decode_UNDEF);
    end;
    var t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = ARBITRARY : integer;
    let wback : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;

</div>

###### Assembler Symbols

\<Vt\>  
<a href="" id="isa_ldap1_advsimd_sngl_vt">​</a>

Is the name of the first or only SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<index\>  
<a href="" id="isa_ldap1_advsimd_sngl_index__4">​</a>

Is the element index, encoded in “Q”.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldap1_advsimd_sngl_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Shared Decode

<div>

    var scale : bits(2) = opcode[2:1];
    let selem : integer = UInt(opcode[0]::R) + 1;
    var replicate : boolean = FALSE;
    var index : integer;
    case scale of
        when ‘11’ =>
            // load and replicate
            if L == ‘0’ || S == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            scale = size;
            replicate = TRUE;
        when ‘00’ =>
            index = UInt(Q::S::size);     // B[0-15]
        when ‘01’ =>
            if size[0] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            index = UInt(Q::S::size[1]);  // H[0-7]
        when ‘10’ =>
            if size[1] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            if size[0] == ‘0’ then
                index = UInt(Q::S);       // S[0-3]
            else
                if S == ‘1’ then EndOfDecode(Decode_UNDEF); end;
                index = UInt(Q);          // D[0-1]
                scale = ‘11’;
            end;
    end;
    let datasize : integer{} = 64 << UInt(Q);
    let esize : integer{} = 8 << UInt(scale);

</div>

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    var address : bits(64);
    var eaddr : bits(64);
    var rval : bits(128);
    var element : bits(esize);
    var offs : bits(64) = Zeros{64};
    let ebytes : integer{} = esize DIV 8;
    let accdesc : AccessDescriptor = CreateAccDescASIMDAcqRel(MemOp_LOAD, tagchecked);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    if replicate then
        // load and replicate to all elements
        for s = 0 to selem - 1 do
            eaddr = AddressIncrement(address, offs, accdesc);
            element = Mem{esize}(eaddr, accdesc);
            // replicate to fill 128- or 64-bit register
            V{datasize}(t) = Replicate{datasize}(element);
            offs = offs + ebytes;
            t = (t + 1) MOD 32;
        end;
    else
        // load/store one element per register
        for s = 0 to selem - 1 do
            rval = V{128}(t);
            eaddr = AddressIncrement(address, offs, accdesc);
            element = Mem{esize}(eaddr, accdesc);
            rval = SetElem{128, esize}(rval, index, element);
            V{128}(t) = rval;
            offs = offs + ebytes;
            t = (t + 1) MOD 32;
        end;
    end;
    if wback then
        if m != 31 then
            offs = X{64}(m);
        end;
        address = AddressAdd(address, offs, accdesc);
        if n == 31 then
            SP{64}() = address;
        else
            X{64}(n) = address;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
