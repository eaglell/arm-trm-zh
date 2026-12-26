##### ​J1.2.114 SPESetDataPhysicalAddress

##### J1.2.114 SPESetDataPhysicalAddress

<div>

    // SPESetDataPhysicalAddress()
    // ===========================
    // Called from SampleLoadStore() to save data physical packet.
    func SPESetDataPhysicalAddress(addrdesc : AddressDescriptor, accdesc : AccessDescriptor)
    begin
        var ns : bit;
        var nse : bit;
        var ch : bit;
        var lat : bits(4);
        case addrdesc.paddress.paspace of
            when PAS_Secure =>
                ns = ‘0’;
                nse = ‘0’;
            when PAS_NonSecure =>
                ns = ‘1’;
                nse = ‘0’;
            when PAS_Realm =>
                ns  = ‘1’;
                nse = ‘1’;
            otherwise =>
                unreachable;
        end;
        if IsFeatureImplemented(FEAT_MTE2) then
            if accdesc.tagchecked then
                ch = ‘1’;
                lat = AArch64_LogicalAddressTag(addrdesc.vaddress);
            else
                ch = ‘0’;
                // If the access is Unchecked, this is an IMPLEMENTATION_DEFINED choice
                // between 0b0000 and the Logical Address Tag
                var zero_unchecked : boolean;
                zero_unchecked = ImpDefBool(“SPE PAT for tag unchecked access zero”);
                if !zero_unchecked then
                    lat = AArch64_LogicalAddressTag(addrdesc.vaddress);
                else
                    lat = Zeros{4};
                end;
            end;
        else
            ch = ‘0’;
            lat = ‘0000’;
        end;
        let paddr : bits(NUM_PABITS) = addrdesc.paddress.address;
        SPESampleAddress[[SPEAddrPosDataPhysical]][55:0] = ZeroExtend{56}(paddr);
        SPESampleAddress[[SPEAddrPosDataPhysical]][63:56] = ns::ch::‘0’::nse::lat;
        SPESampleAddressValid[[SPEAddrPosDataPhysical]] = TRUE;
    end;

</div>
