##### ​J1.2.299 AArch64_CanonicalTagCheck

##### J1.2.299 AArch64_CanonicalTagCheck

<div>

    // AArch64_CanonicalTagCheck()
    // ===========================
    // Performs a Canonical Tag Check operation for a memory access and
    // returns whether the check passed.
    func AArch64_CanonicalTagCheck(memaddrdesc : AddressDescriptor, ltag : bits(4)) => boolean
    begin
        let expected_tag : bits(4) = if memaddrdesc.vaddress[55] == ‘0’ then ‘0000’ else ‘1111’;
        return ltag == expected_tag;
    end;

</div>
