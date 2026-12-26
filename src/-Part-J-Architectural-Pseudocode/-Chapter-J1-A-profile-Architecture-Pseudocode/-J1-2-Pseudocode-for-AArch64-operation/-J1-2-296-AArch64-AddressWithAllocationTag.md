##### ​J1.2.296
AArch64_AddressWithAllocationTag

##### J1.2.296 AArch64_AddressWithAllocationTag

<div>

    // AArch64_AddressWithAllocationTag()
    // ==================================
    // Generate a 64-bit value containing a Logical Address Tag from a 64-bit
    // virtual address and an Allocation Tag.
    func AArch64_AddressWithAllocationTag(address : bits(64), allocation_tag : bits(4)) => bits(64)
    begin
        return address[63:60]::allocation_tag::address[55:0];
    end;

</div>
