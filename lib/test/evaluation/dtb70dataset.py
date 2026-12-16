import numpy as np
from lib.test.evaluation.data import Sequence, BaseDataset, SequenceList
from lib.test.utils.load_text import load_text


class DTB70Dataset(BaseDataset):
    """ NAT2021 dataset.
    """

    def __init__(self):
        super().__init__()
        self.base_path = self.env_settings.dtb70_path
        self.sequence_info_list = self._get_sequence_info_list()

    def get_sequence_list(self):
        return SequenceList([self._construct_sequence(s) for s in self.sequence_info_list])

    def _construct_sequence(self, sequence_info):
        sequence_path = sequence_info['path']
        nz = sequence_info['nz']
        ext = sequence_info['ext']
        start_frame = sequence_info['startFrame']
        end_frame = sequence_info['endFrame']

        init_omit = 0
        if 'initOmit' in sequence_info:
            init_omit = sequence_info['initOmit']

        frames = ['{base_path}/{sequence_path}/{frame:0{nz}}.{ext}'.format(base_path=self.base_path,
                                                                           sequence_path=sequence_path, frame=frame_num,
                                                                           nz=nz, ext=ext) for frame_num in
                  range(start_frame + init_omit, end_frame + 1)]

        anno_path = '{}/{}'.format(self.base_path, sequence_info['anno_path'])

        ground_truth_rect = load_text(str(anno_path), delimiter=',', dtype=np.float64, backend='numpy')

        return Sequence(sequence_info['name'], frames, 'uav', ground_truth_rect[init_omit:, :],
                        object_class=sequence_info['object_class'])

    def _get_sequence_info_list(self):
        sequence_info_list = [
            {"name": "Animal1", "path": "data_seq/Animal1/img", "startFrame": 1, "endFrame": 147, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Animal1.txt", "object_class": "other"},
            {"name": "Animal2", "path": "data_seq/Animal2/img", "startFrame": 1, "endFrame": 149, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Animal2.txt", "object_class": "other"},
            {"name": "Animal3", "path": "data_seq/Animal3/img", "startFrame": 1, "endFrame": 309, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Animal3.txt", "object_class": "other"},
            {"name": "Animal4", "path": "data_seq/Animal4/img", "startFrame": 1, "endFrame": 167, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Animal4.txt", "object_class": "other"},
            {"name": "Basketball", "path": "data_seq/Basketball/img", "startFrame": 1, "endFrame": 427, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Basketball.txt", "object_class": "other"},
            {"name": "BMX2", "path": "data_seq/BMX2/img", "startFrame": 1, "endFrame": 160, "nz": 5,
             "ext": "jpg", "anno_path": "anno/BMX2.txt", "object_class": "other"},
            {"name": "BMX3", "path": "data_seq/BMX3/img", "startFrame": 1, "endFrame": 121, "nz": 5,
             "ext": "jpg", "anno_path": "anno/BMX3.txt", "object_class": "other"},
            {"name": "BMX4", "path": "data_seq/BMX4/img", "startFrame": 1, "endFrame": 364, "nz": 5,
             "ext": "jpg", "anno_path": "anno/BMX4.txt", "object_class": "other"},
            {"name": "BMX5", "path": "data_seq/BMX5/img", "startFrame": 1, "endFrame": 277, "nz": 5,
             "ext": "jpg", "anno_path": "anno/BMX5.txt", "object_class": "other"},
            {"name": "Car2", "path": "data_seq/Car2/img", "startFrame": 1, "endFrame": 74, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Car2.txt", "object_class": "other"},
            {"name": "Car4", "path": "data_seq/Car4/img", "startFrame": 1, "endFrame": 217, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Car4.txt", "object_class": "other"},
            {"name": "Car5", "path": "data_seq/Car5/img", "startFrame": 1, "endFrame": 84, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Car5.txt", "object_class": "other"},
            {"name": "Car6", "path": "data_seq/Car6/img", "startFrame": 1, "endFrame": 381, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Car6.txt", "object_class": "other"},
            {"name": "Car8", "path": "data_seq/Car8/img", "startFrame": 1, "endFrame": 319, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Car8.txt", "object_class": "other"},
            {"name": "ChasingDrones", "path": "data_seq/ChasingDrones/img", "startFrame": 1, "endFrame": 212, "nz": 5,
             "ext": "jpg", "anno_path": "anno/ChasingDrones.txt", "object_class": "other"},
            {"name": "Girl1", "path": "data_seq/Girl1/img", "startFrame": 1, "endFrame": 218, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Girl1.txt", "object_class": "other"},
            {"name": "Girl2", "path": "data_seq/Girl2/img", "startFrame": 1, "endFrame": 626, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Girl2.txt", "object_class": "other"},
            {"name": "Gull1", "path": "data_seq/Gull1/img", "startFrame": 1, "endFrame": 120, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Gull1.txt", "object_class": "other"},
            {"name": "Gull2", "path": "data_seq/Gull2/img", "startFrame": 1, "endFrame": 237, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Gull2.txt", "object_class": "other"},
            {"name": "Horse1", "path": "data_seq/Horse1/img", "startFrame": 1, "endFrame": 149, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Horse1.txt", "object_class": "other"},
            {"name": "Horse2", "path": "data_seq/Horse2/img", "startFrame": 1, "endFrame": 126, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Horse2.txt", "object_class": "other"},
            {"name": "Kiting", "path": "data_seq/Kiting/img", "startFrame": 1, "endFrame": 129, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Kiting.txt", "object_class": "other"},
            {"name": "ManRunning1", "path": "data_seq/ManRunning1/img", "startFrame": 1, "endFrame": 619, "nz": 5,
             "ext": "jpg", "anno_path": "anno/ManRunning1.txt", "object_class": "other"},
            {"name": "ManRunning2", "path": "data_seq/ManRunning2/img", "startFrame": 1, "endFrame": 260, "nz": 5,
             "ext": "jpg", "anno_path": "anno/ManRunning2.txt", "object_class": "other"},
            {"name": "Motor1", "path": "data_seq/Motor1/img", "startFrame": 1, "endFrame": 78, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Motor1.txt", "object_class": "other"},
            {"name": "Motor2", "path": "data_seq/Motor2/img", "startFrame": 1, "endFrame": 68, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Motor2.txt", "object_class": "other"},
            {"name": "MountainBike1", "path": "data_seq/MountainBike1/img", "startFrame": 1, "endFrame": 109, "nz": 5,
             "ext": "jpg", "anno_path": "anno/MountainBike1.txt", "object_class": "other"},
            {"name": "MountainBike5", "path": "data_seq/MountainBike5/img", "startFrame": 1, "endFrame": 107, "nz": 5,
             "ext": "jpg", "anno_path": "anno/MountainBike5.txt", "object_class": "other"},
            {"name": "MountainBike6", "path": "data_seq/MountainBike6/img", "startFrame": 1, "endFrame": 81, "nz": 5,
             "ext": "jpg", "anno_path": "anno/MountainBike6.txt", "object_class": "other"},
            {"name": "Paragliding3", "path": "data_seq/Paragliding3/img", "startFrame": 1, "endFrame": 211, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Paragliding3.txt", "object_class": "other"},
            {"name": "Paragliding5", "path": "data_seq/Paragliding5/img", "startFrame": 1, "endFrame": 220, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Paragliding5.txt", "object_class": "other"},
            {"name": "RaceCar", "path": "data_seq/RaceCar/img", "startFrame": 1, "endFrame": 80, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RaceCar.txt", "object_class": "other"},
            {"name": "RaceCar1", "path": "data_seq/RaceCar1/img", "startFrame": 1, "endFrame": 249, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RaceCar1.txt", "object_class": "other"},
            {"name": "RcCar3", "path": "data_seq/RcCar3/img", "startFrame": 1, "endFrame": 202, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar3.txt", "object_class": "other"},
            {"name": "RcCar4", "path": "data_seq/RcCar4/img", "startFrame": 1, "endFrame": 699, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar4.txt", "object_class": "other"},
            {"name": "RcCar5", "path": "data_seq/RcCar5/img", "startFrame": 1, "endFrame": 330, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar5.txt", "object_class": "other"},
            {"name": "RcCar6", "path": "data_seq/RcCar6/img", "startFrame": 1, "endFrame": 210, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar6.txt", "object_class": "other"},
            {"name": "RcCar7", "path": "data_seq/RcCar7/img", "startFrame": 1, "endFrame": 287, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar7.txt", "object_class": "other"},
            {"name": "RcCar8", "path": "data_seq/RcCar8/img", "startFrame": 1, "endFrame": 211, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar8.txt", "object_class": "other"},
            {"name": "RcCar9", "path": "data_seq/RcCar9/img", "startFrame": 1, "endFrame": 208, "nz": 5,
             "ext": "jpg", "anno_path": "anno/RcCar9.txt", "object_class": "other"},
            {"name": "Sheep1", "path": "data_seq/Sheep1/img", "startFrame": 1, "endFrame": 391, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Sheep1.txt", "object_class": "other"},
            {"name": "Sheep2", "path": "data_seq/Sheep2/img", "startFrame": 1, "endFrame": 251, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Sheep2.txt", "object_class": "other"},
            {"name": "SkateBoarding4", "path": "data_seq/SkateBoarding4/img", "startFrame": 1, "endFrame": 201, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SkateBoarding4.txt", "object_class": "other"},
            {"name": "Skiing1", "path": "data_seq/Skiing1/img", "startFrame": 1, "endFrame": 87, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Skiing1.txt", "object_class": "other"},
            {"name": "Skiing2", "path": "data_seq/Skiing2/img", "startFrame": 1, "endFrame": 178, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Skiing2.txt", "object_class": "other"},
            {"name": "SnowBoarding2", "path": "data_seq/SnowBoarding2/img", "startFrame": 1, "endFrame": 117, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SnowBoarding2.txt", "object_class": "other"},
            {"name": "SnowBoarding4", "path": "data_seq/SnowBoarding4/img", "startFrame": 1, "endFrame": 109, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SnowBoarding4.txt", "object_class": "other"},
            {"name": "SnowBoarding6", "path": "data_seq/SnowBoarding6/img", "startFrame": 1, "endFrame": 100, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SnowBoarding6.txt", "object_class": "other"},
            {"name": "Soccer1", "path": "data_seq/Soccer1/img", "startFrame": 1, "endFrame": 613, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Soccer1.txt", "object_class": "other"},
            {"name": "Soccer2", "path": "data_seq/Soccer2/img", "startFrame": 1, "endFrame": 233, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Soccer2.txt", "object_class": "other"},
            {"name": "SpeedCar2", "path": "data_seq/SpeedCar2/img", "startFrame": 1, "endFrame": 308, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SpeedCar2.txt", "object_class": "other"},
            {"name": "SpeedCar4", "path": "data_seq/SpeedCar4/img", "startFrame": 1, "endFrame": 164, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SpeedCar4.txt", "object_class": "other"},
            {"name": "StreetBasketball1", "path": "data_seq/StreetBasketball1/img", "startFrame": 1, "endFrame": 241,
             "nz": 5,
             "ext": "jpg", "anno_path": "anno/StreetBasketball1.txt", "object_class": "other"},
            {"name": "StreetBasketball2", "path": "data_seq/StreetBasketball2/img", "startFrame": 1, "endFrame": 114,
             "nz": 5,
             "ext": "jpg", "anno_path": "anno/StreetBasketball2.txt", "object_class": "other"},
            {"name": "StreetBasketball3", "path": "data_seq/StreetBasketball3/img", "startFrame": 1, "endFrame": 501,
             "nz": 5,
             "ext": "jpg", "anno_path": "anno/StreetBasketball3.txt", "object_class": "other"},
            {"name": "SUP2", "path": "data_seq/SUP2/img", "startFrame": 1, "endFrame": 133, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SUP2.txt", "object_class": "other"},
            {"name": "SUP4", "path": "data_seq/SUP4/img", "startFrame": 1, "endFrame": 295, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SUP4.txt", "object_class": "other"},
            {"name": "SUP5", "path": "data_seq/SUP5/img", "startFrame": 1, "endFrame": 222, "nz": 5,
             "ext": "jpg", "anno_path": "anno/SUP5.txt", "object_class": "other"},
            {"name": "Surfing03", "path": "data_seq/Surfing03/img", "startFrame": 1, "endFrame": 117, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Surfing03.txt", "object_class": "other"},
            {"name": "Surfing04", "path": "data_seq/Surfing04/img", "startFrame": 1, "endFrame": 158, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Surfing04.txt", "object_class": "other"},
            {"name": "Surfing06", "path": "data_seq/Surfing06/img", "startFrame": 1, "endFrame": 106, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Surfing06.txt", "object_class": "other"},
            {"name": "Surfing10", "path": "data_seq/Surfing10/img", "startFrame": 1, "endFrame": 165, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Surfing10.txt", "object_class": "other"},
            {"name": "Surfing12", "path": "data_seq/Surfing12/img", "startFrame": 1, "endFrame": 135, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Surfing12.txt", "object_class": "other"},
            {"name": "Vaulting", "path": "data_seq/Vaulting/img", "startFrame": 1, "endFrame": 171, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Vaulting.txt", "object_class": "other"},
            {"name": "Wakeboarding1", "path": "data_seq/Wakeboarding1/img", "startFrame": 1, "endFrame": 77, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Wakeboarding1.txt", "object_class": "other"},
            {"name": "Wakeboarding2", "path": "data_seq/Wakeboarding2/img", "startFrame": 1, "endFrame": 76, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Wakeboarding2.txt", "object_class": "other"},
            {"name": "Walking", "path": "data_seq/Walking/img", "startFrame": 1, "endFrame": 395, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Walking.txt", "object_class": "other"},
            {"name": "Yacht2", "path": "data_seq/Yacht2/img", "startFrame": 1, "endFrame": 239, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Yacht2.txt", "object_class": "other"},
            {"name": "Yacht4", "path": "data_seq/Yacht4/img", "startFrame": 1, "endFrame": 461, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Yacht4.txt", "object_class": "other"},
            {"name": "Zebra", "path": "data_seq/Zebra/img", "startFrame": 1, "endFrame": 177, "nz": 5,
             "ext": "jpg", "anno_path": "anno/Zebra.txt", "object_class": "other"},
        ]

        return sequence_info_list