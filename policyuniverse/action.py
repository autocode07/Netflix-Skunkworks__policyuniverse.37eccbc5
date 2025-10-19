#     Copyright 2018 Netflix, Inc.
#
#     Licensed under the Apache License, Version 2.0 (the "License");
#     you may not use this file except in compliance with the License.
#     You may obtain a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
#     Unless required by applicable law or agreed to in writing, software
#     distributed under the License is distributed on an "AS IS" BASIS,
#     WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#     See the License for the specific language governing permissions and
#     limitations under the License.
"""
.. module: policyuniverse.action
    :platform: Unix

.. version:: $$VERSION$$
.. moduleauthor::  Patrick Kelley <patrickbarrettkelley@gmail.com> @patrickbkelley

"""


def build_service_actions_from_service_data(service_data):
    """TODO: Implement this function"""
    if not service_data:
        return {}
    
    service_actions = {}
    
    for service_name, service_info in service_data.items():
        if isinstance(service_info, dict) and 'actions' in service_info:
            actions = service_info['actions']
            if isinstance(actions, dict):
                service_actions[service_name] = list(actions.keys())
            elif isinstance(actions, list):
                service_actions[service_name] = actions
            else:
                service_actions[service_name] = []
        else:
            service_actions[service_name] = []
    
    return service_actions


# TODO: Helper Action class
# May also want to create a service.py
