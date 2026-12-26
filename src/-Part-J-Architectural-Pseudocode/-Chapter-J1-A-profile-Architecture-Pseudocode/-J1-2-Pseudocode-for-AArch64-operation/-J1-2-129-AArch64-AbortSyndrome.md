##### ​J1.2.129 AArch64_AbortSyndrome

##### J1.2.129 AArch64_AbortSyndrome

<div>

    // AArch64_AbortSyndrome()
    // =======================
    // Creates an exception syndrome record for Abort and Watchpoint exceptions
    // from an AArch64 translation regime.
    func AArch64_AbortSyndrome(exceptype : Exception, fault : FaultRecord,
                               target_el : bits(2)) => ExceptionRecord
    begin
        var except : ExceptionRecord = ExceptionSyndrome(exceptype);
        except.syndrome = AArch64_FaultSyndrome(exceptype, fault, target_el);
        if exceptype IN {Exception_NV2Watchpoint, Exception_Watchpoint} then
            except.vaddress = fault.watchptinfo.vaddress;
        elsif fault.statuscode == Fault_TagCheck then
            if IsFeatureImplemented(FEAT_MTE_TAGGED_FAR) then
                except.vaddress = ZeroExtend{64}(fault.vaddress);
            else
                except.vaddress = ARBITRARY : bits(4) :: fault.vaddress[59:0];
            end;
        else
            except.vaddress = ZeroExtend{64}(fault.vaddress);
        end;
        if IPAValid(fault) then
            except.ipavalid = TRUE;
            except.NS = if fault.ipaddress.paspace == PAS_NonSecure then ‘1’ else ‘0’;
            except.ipaddress = fault.ipaddress.address;
        else
            except.ipavalid = FALSE;
        end;
        if except.syndrome.iss[24, 14] == ‘01’ then
            except.pavalid  = TRUE;
            except.paddress = fault.paddress;
        else
            except.pavalid  = FALSE;
            except.paddress = ARBITRARY : FullAddress;
        end;
        return except;
    end;

</div>
