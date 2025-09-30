import numpy as np
import pandas as pd
from collections import deque
from src.pipeline.interface_pipeline_component import PipelineComponent


class DynamicSamplesBuilder(PipelineComponent):
    def __init__(self):
        super().__init__()
        self.input_type = pd.DataFrame
        self.output_type = (list, np.ndarray)
        self.frame_queue = deque(maxlen=self.sample_size)

    def run(self, input_data):
        new_frame = input_data
        new_frame = new_frame.drop(columns = ["timestamp"])
        self.frame_queue.append(new_frame)
        if len(self.frame_queue) < self.sample_size:
            for _ in range(self.sample_size-1):
                self.frame_queue.append(new_frame)
        sample_df = pd.concat([df for df in self.frame_queue])

        return [sample_df], None


if __name__ == "__main__":
    frame1 = pd.DataFrame({'A': [3], 'B': [4], 'C': [5]})
    frame2 = pd.DataFrame({'A': [3], 'B': [5], 'C': [1]})
    frame3 = pd.DataFrame({'A': [6], 'B': [5], 'C': [7]})
    dynamic_samples_builder = DynamicSamplesBuilder()
    print(dynamic_samples_builder.run(frame1))
    print(dynamic_samples_builder.run(frame2))
    print(dynamic_samples_builder.run(frame3))
    print(type(dynamic_samples_builder.run(frame3)))


