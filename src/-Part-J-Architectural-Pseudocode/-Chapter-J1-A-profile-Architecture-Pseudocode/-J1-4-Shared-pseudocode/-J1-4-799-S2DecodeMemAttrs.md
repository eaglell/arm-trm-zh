##### ​J1.4.799 S2DecodeMemAttrs

##### J1.4.799 S2DecodeMemAttrs

<div>

    // S2DecodeMemAttrs()
    // ==================
    // Decode stage 2 memory attributes when FWB is 0
    func S2DecodeMemAttrs(attr_in : bits(4), sh : bits(2), s2aarch64 : boolean) => MemoryAttributes
    begin
        var memattrs : MemoryAttributes;
        var attr : bits(4);
        if S2ResMemAttr(s2aarch64, attr_in) then
            // Map reserved encodings to an allocated encoding
            (-, attr) = ConstrainUnpredictableBits{4}(Unpredictable_S2RESMEMATTR);
        else
            attr = attr_in;
        end;
        case attr of
            when ‘00xx’ => // Device memory
                memattrs.memtype      = MemType_Device;
                memattrs.device       = DecodeDevice(attr[1:0]);
            when ‘0100’ => // Normal, Inner+Outer WB cacheable NoTagAccess memory
                assert s2aarch64 && IsFeatureImplemented(FEAT_MTE_PERM);
                memattrs.memtype      = MemType_Normal;
                memattrs.outer        = S2DecodeCacheability(‘11’); // Write-back
                memattrs.inner        = S2DecodeCacheability(‘11’); // Write-back
            otherwise =>   // Normal memory
                memattrs.memtype      = MemType_Normal;
                memattrs.outer        = S2DecodeCacheability(attr[3:2]);
                memattrs.inner        = S2DecodeCacheability(attr[1:0]);
        end;
        memattrs.shareability = DecodeShareability(sh);
        if s2aarch64 && IsFeatureImplemented(FEAT_MTE_PERM) then
            memattrs.notagaccess = attr == ‘0100’;
        else
            memattrs.notagaccess = FALSE;
        end;
        return memattrs;
    end;

</div>
