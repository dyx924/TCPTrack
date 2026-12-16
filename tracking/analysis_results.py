import _init_paths
import matplotlib.pyplot as plt

import webcolors

if not hasattr(webcolors, 'CSS3_HEX_TO_NAMES'):
    try:
        from webcolors import CSS3_NAMES_TO_HEX

        webcolors.CSS3_HEX_TO_NAMES = {v: k for k, v in CSS3_NAMES_TO_HEX.items()}
    except ImportError:
        webcolors.CSS3_HEX_TO_NAMES = {
            '#000000': 'black', '#ffffff': 'white', '#ff0000': 'red',
            '#00ff00': 'lime', '#0000ff': 'blue', '#ffff00': 'yellow',
            '#00ffff': 'cyan', '#ff00ff': 'magenta', '#c0c0c0': 'silver',
            '#808080': 'gray', '#800000': 'maroon', '#808000': 'olive',
            '#008000': 'green', '#800080': 'purple', '#008080': 'teal',
            '#ffa500': 'orange'
        }
import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

plt.rcParams['figure.figsize'] = [8, 8]

from lib.test.analysis.plot_results import plot_results, print_results, print_per_sequence_results
from lib.test.evaluation import get_dataset, trackerlist

trackers = []
dataset_name = 'uav123'

"""UAV123""" """UAVTrack112"""
trackers.extend(trackerlist(name='tcptrack', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='TCPTrack'))
trackers.extend(trackerlist(name='ortrack', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='ORTrack'))
trackers.extend(trackerlist(name='sglatrack', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='SGLATrack'))
trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='OStrack'))
trackers.extend(trackerlist(name='smat', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='SMAT'))
trackers.extend(trackerlist(name='transt', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='TransT'))
trackers.extend(trackerlist(name='dcpt', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='DCPT'))
trackers.extend(trackerlist(name='mambanut', parameter_name=dataset_name, dataset_name=dataset_name,
                            run_ids=None, display_name='MambaNut'))




"""UAV123_10fps"""
# trackers.extend(trackerlist(name='our', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TCPTrack'))


"""dtb70"""
# trackers.extend(trackerlist(name='our', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TCPTrack'))
# trackers.extend(trackerlist(name='ortrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='ORTrack'))
# trackers.extend(trackerlist(name='sglatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SGLATrack'))
# trackers.extend(trackerlist(name='evptrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='EVPTrack'))
# trackers.extend(trackerlist(name='smat', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SMAT'))
# trackers.extend(trackerlist(name='dimp50', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='DiMP50'))
# trackers.extend(trackerlist(name='smalltrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SmallTrack'))
# trackers.extend(trackerlist(name='grm', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='GRM'))
# trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='OSTrack'))
# trackers.extend(trackerlist(name='siamban', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamBAN'))
# trackers.extend(trackerlist(name='seqtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SeqTrack'))
# trackers.extend(trackerlist(name='cttrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='CTTrack'))
# trackers.extend(trackerlist(name='simtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SimTrack'))



# trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='OSTrack'))
# trackers.extend(trackerlist(name='transt', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TransT'))
#
# trackers.extend(trackerlist(name='siamban', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamBAN'))
# trackers.extend(trackerlist(name='siamcar', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamCAR'))
#
# trackers.extend(trackerlist(name='avtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='avtrack'))
# trackers.extend(trackerlist(name='trdimp', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='trdimp'))
# trackers.extend(trackerlist(name='odtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='odtrack'))
# trackers.extend(trackerlist(name='siamrpn', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamRPN'))
# trackers.extend(trackerlist(name='siamrpn++', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamRPN++'))

"""UAV20L"""
# trackers.extend(trackerlist(name='our', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TCPTrack'))
# trackers.extend(trackerlist(name='ortrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='ORTrack'))
# trackers.extend(trackerlist(name='sglatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SGLATrack'))
# trackers.extend(trackerlist(name='smat', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SMAT'))
# trackers.extend(trackerlist(name='avtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='AVTrack'))
# trackers.extend(trackerlist(name='smalltrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SmallTrack'))
# trackers.extend(trackerlist(name='grm', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='GRM'))
#
# trackers.extend(trackerlist(name='simtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SimTrack'))
# trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='OSTrack'))
# trackers.extend(trackerlist(name='hift', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='HiFT'))
# trackers.extend(trackerlist(name='transt', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TransT'))
# trackers.extend(trackerlist(name='siamban', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamBAN'))
# trackers.extend(trackerlist(name='siamcar', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamCAR'))
# trackers.extend(trackerlist(name='SiamRPN++', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamRPN++'))

# trackers.extend(trackerlist(name='artrackv2', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='ARTrackv2'))
# trackers.extend(trackerlist(name='evptrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='evprtrack'))
# trackers.extend(trackerlist(name='aqatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='aqatrack'))
# trackers.extend(trackerlist(name='hiptrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='hiptrack'))
# trackers.extend(trackerlist(name='seqtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='seqtrack'))
# trackers.extend(trackerlist(name='cttrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='cttrack'))
# trackers.extend(trackerlist(name='siamrpn', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamRPN'))


"""UAVDT"""
# trackers.extend(trackerlist(name='our', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TCPTrack'))
# trackers.extend(trackerlist(name='ortrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='ORTrack'))
# trackers.extend(trackerlist(name='sglatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SGLATrack'))
# trackers.extend(trackerlist(name='evptrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='EVPTrack'))
# trackers.extend(trackerlist(name='smat', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SMAT'))
# trackers.extend(trackerlist(name='avtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='AVTrack'))
# trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='OSTrack'))
# trackers.extend(trackerlist(name='aqatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='AQATrack'))
# trackers.extend(trackerlist(name='hiptrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='HIPTrack'))
# trackers.extend(trackerlist(name='grm', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='GRM'))
# trackers.extend(trackerlist(name='seqtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SeqTrack'))
# trackers.extend(trackerlist(name='cttrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='CTTrack'))
# trackers.extend(trackerlist(name='trdimp', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TrDiMP'))


"""latot"""
# trackers.extend(trackerlist(name='our', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='TCPTrack'))
# trackers.extend(trackerlist(name='ortrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='ORTrack'))
# trackers.extend(trackerlist(name='sglatrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SGLATrack'))
# trackers.extend(trackerlist(name='smat', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SMAT'))
# trackers.extend(trackerlist(name='avtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='AVTrack'))
# trackers.extend(trackerlist(name='smalltrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SmallTrack'))
# trackers.extend(trackerlist(name='grm', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='GRM'))
# trackers.extend(trackerlist(name='cttrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='CTTrack'))
# trackers.extend(trackerlist(name='simtrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SimTrack'))
# trackers.extend(trackerlist(name='ostrack', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='OSTrack'))
# trackers.extend(trackerlist(name='Ocean', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='Ocean'))
# trackers.extend(trackerlist(name='SiamBAN', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamBAN'))
# trackers.extend(trackerlist(name='SiamFC++', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamFC++'))
# trackers.extend(trackerlist(name='siamrpn++', parameter_name=dataset_name, dataset_name=dataset_name,
#                             run_ids=None, display_name='SiamRPN++'))




dataset = get_dataset(dataset_name)
# dataset = get_dataset('otb', 'nfs', 'uav', 'tc128ce')

# plot_results(trackers, dataset, 'uavdt', merge_results=True, plot_types=('success', 'norm_prec', 'prec'),
#               skip_missing_seq=False, force_evaluation=True, plot_bin_gap=0.05)

print_results(trackers, dataset, dataset_name, merge_results=True, plot_types=('success', 'norm_prec', 'prec'))
# print_results(trackers, dataset, 'UNO', merge_results=True, plot_types=('success', 'prec'))