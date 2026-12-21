from fastapi import Request

from sudeo_backend.modules.enquiries.application.submit import SubmitEnquiry


def get_submit_enquiry(request: Request) -> SubmitEnquiry:
    return request.app.state.enquiries
